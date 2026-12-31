"""Daily reset of the demo data (DEMO_MODE only).

Mirrors GlamFit's ``demo_maybe_reset``/``demo_last_reset`` (see
``includes/core/demo.php``), adapted to a single gunicorn worker instead of
MySQL's ``GET_LOCK``: a plain in-process ``threading.Lock`` is exactly as
good a mutex as a database lock when there is only one process, which is
what "gunicorn -w 1" (see render.yaml) guarantees.

The last-reset timestamp lives in a file next to the database rather than a
table, so a schema change is never needed for this (no migration, nothing
for `flask db check` to disagree about) — and because the demo's SQLite file
and this file sit on the same ephemeral disk, they are already consistent
with each other across a restart: a fresh container has neither, seeds once
at startup (see Dockerfile), and starts its own 24-hour clock from there.
"""

import os
import threading
import time

from flask import current_app

from app.cli import run_seed
from app.extensions import db

_lock = threading.Lock()


def _state_file():
    return os.path.join(current_app.instance_path, "demo_reset.txt")


def _last_reset():
    path = _state_file()

    try:
        with open(path, "r", encoding="utf-8") as state_file:
            return float(state_file.read().strip())
    except (OSError, ValueError):
        return 0.0


def _record_reset():
    os.makedirs(current_app.instance_path, exist_ok=True)

    with open(_state_file(), "w", encoding="utf-8") as state_file:
        state_file.write(str(time.time()))


def reset_now():
    """Empty the demo tables and reseed. Always runs, regardless of age."""
    run_seed(reset=True)
    db.session.commit()
    _record_reset()


def maybe_reset():
    """Reset the demo data once ``DEMO_RESET_HOURS`` have passed.

    Safe to call on every request — cheap (one file read) when no reset is
    due, and the lock means only one request per process ever does the
    expensive part even if several arrive together right at the boundary.
    """
    hours = current_app.config.get("DEMO_RESET_HOURS", 24)

    if time.time() - _last_reset() < hours * 3600:
        return

    if not _lock.acquire(blocking=False):
        # Another request in this worker is already resetting.
        return

    try:
        if time.time() - _last_reset() < hours * 3600:
            return
        current_app.logger.info("Demo data is due for its daily reset.")
        reset_now()
    finally:
        _lock.release()
