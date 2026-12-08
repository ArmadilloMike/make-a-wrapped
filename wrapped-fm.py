"""Legacy entrypoint for running the Make a Wrapped Flask application."""

from __future__ import annotations

import os
import sys

from wrapped_fm import create_app

app = create_app()


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else os.getenv("HOST", "0.0.0.0")
    port = int(sys.argv[2] if len(sys.argv) > 2 else os.getenv("PORT", "5000"))
    app.run(host=host, port=port)
