"""Portable advisory file locking.

The app uses lock files to coordinate workers and processes. POSIX has
``fcntl.flock`` for this, Windows has byte-range locks through ``msvcrt``. Both
release the lock when the handle is closed, which is what the callers rely on.
"""

from __future__ import annotations

import os
import time
from typing import Any, Optional, Union

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows
    fcntl = None

try:
    import msvcrt
except ImportError:  # pragma: no cover - POSIX
    msvcrt = None

FileLockTarget = Union[int, Any]

_POLL_INTERVAL = 0.05


def _fileno(target: FileLockTarget) -> int:
    return target if isinstance(target, int) else target.fileno()


def _acquire_once(fd: int) -> bool:
    if fcntl is not None:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError:
            return False
    if msvcrt is not None:
        try:
            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            return True
        except OSError:
            return False
    # No locking primitive available; proceed rather than breaking the app.
    return True


def lock(target: FileLockTarget, blocking: bool = True, timeout: Optional[float] = None) -> bool:
    """Acquire an exclusive advisory lock.

    ``blocking`` waits until the lock is free. ``timeout`` caps that wait and
    returns ``False`` instead (``None`` waits forever). With ``blocking=False``
    it makes a single attempt.
    """
    fd = _fileno(target)
    if _acquire_once(fd):
        return True
    if not blocking:
        return False
    deadline = None if timeout is None else time.monotonic() + max(0.0, timeout)
    while True:
        if deadline is not None and time.monotonic() >= deadline:
            return False
        time.sleep(_POLL_INTERVAL)
        if _acquire_once(fd):
            return True


def unlock(target: FileLockTarget) -> None:
    fd = _fileno(target)
    if fcntl is not None:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        except OSError:
            pass
    elif msvcrt is not None:
        try:
            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        except OSError:
            pass
