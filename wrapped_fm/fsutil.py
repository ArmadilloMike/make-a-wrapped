"""Small cross-platform filesystem helpers."""

from __future__ import annotations

import os
import time
from typing import Union

PathLike = Union[str, "os.PathLike[str]"]


def replace(src: PathLike, dst: PathLike, attempts: int = 20, delay: float = 0.05) -> None:
    """Like :func:`os.replace`, but retries briefly on Windows.

    Windows refuses to replace a file while another handle has it open. The app
    reads cached files for short periods, so a few retries cover the overlap.
    """
    for attempt in range(attempts):
        try:
            os.replace(src, dst)
            return
        except PermissionError:
            if attempt + 1 >= attempts:
                raise
            time.sleep(delay)
