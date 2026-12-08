from __future__ import annotations

import logging
import os
import queue
import struct
import subprocess
import threading
import time
from pathlib import Path

from . import node_stats

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RENDERER = PROJECT_ROOT / "scripts" / "render-wrapped.mjs"
# restart a process now and then so native canvas memory can't creep up forever
RENDERS_PER_PROCESS = 500


class RenderTimeout(Exception):
    pass


class RenderUnavailable(Exception):
    pass


class RenderFailed(Exception):
    pass


class _Process:
    def __init__(self):
        self.proc = subprocess.Popen(
            ["node", "--max-old-space-size=128", str(RENDERER), "--serve"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            cwd=PROJECT_ROOT,
        )
        self.renders = 0
        self._buffer = bytearray()
        self._condition = threading.Condition()
        self._closed = False
        # selectors can't wait on pipes on Windows, so a reader thread feeds a buffer
        self._reader = threading.Thread(target=self._read_output, name="wrapped-renderer", daemon=True)
        self._reader.start()

    def _read_output(self) -> None:
        stream = self.proc.stdout
        try:
            while True:
                chunk = stream.read1(65536)
                if not chunk:
                    break
                with self._condition:
                    self._buffer.extend(chunk)
                    self._condition.notify_all()
        except (OSError, ValueError):
            pass
        finally:
            with self._condition:
                self._closed = True
                self._condition.notify_all()

    def alive(self) -> bool:
        return self.proc.poll() is None

    def kill(self):
        try:
            self.proc.kill()
            self.proc.wait(timeout=5)
        except (OSError, subprocess.TimeoutExpired):
            pass

    def _read(self, size: int, deadline: float) -> bytes:
        with self._condition:
            while len(self._buffer) < size:
                if self._closed:
                    raise RenderUnavailable("renderer exited")
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise RenderTimeout()
                self._condition.wait(remaining)
            data = bytes(self._buffer[:size])
            del self._buffer[:size]
            return data

    def render(self, payload: bytes, timeout: float) -> bytes:
        deadline = time.monotonic() + timeout
        try:
            self.proc.stdin.write(struct.pack(">I", len(payload)) + payload)
            self.proc.stdin.flush()
        except OSError as error:
            raise RenderUnavailable("renderer exited") from error
        status, size = struct.unpack(">BI", self._read(5, deadline))
        body = self._read(size, deadline)
        self.renders += 1
        if status:
            raise RenderFailed(body.decode("utf-8", errors="replace"))
        return body


class RenderPool:
    def __init__(self, size: int):
        self._idle: queue.LifoQueue[_Process | None] = queue.LifoQueue()
        for _ in range(size):
            self._idle.put(None)
        self._pid = os.getpid()
        self._lock = threading.Lock()

    def _reset_after_fork(self):
        # gunicorn forks after import, a child must not share the parent's pipes
        with self._lock:
            if self._pid == os.getpid():
                return
            size = self._idle.qsize()
            self._idle = queue.LifoQueue()
            for _ in range(size):
                self._idle.put(None)
            self._pid = os.getpid()

    def render(self, payload: bytes, timeout: float = 20) -> bytes:
        self._reset_after_fork()
        try:
            process = self._idle.get(timeout=timeout)
        except queue.Empty as error:
            raise RenderTimeout() from error
        try:
            if process is None or not process.alive() or process.renders >= RENDERS_PER_PROCESS:
                if process is not None:
                    process.kill()
                try:
                    process = _Process()
                except OSError as error:
                    process = None
                    raise RenderUnavailable("node could not be started") from error
            started = time.perf_counter()
            try:
                body = process.render(payload, timeout)
            except (RenderTimeout, RenderUnavailable):
                node_stats.record_render(time.perf_counter() - started, False)
                process.kill()
                process = None
                raise
            except RenderFailed:
                node_stats.record_render(time.perf_counter() - started, False)
                raise
            node_stats.record_render(time.perf_counter() - started, True)
            return body
        finally:
            self._idle.put(process)
