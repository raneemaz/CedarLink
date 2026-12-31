#!/bin/sh
# Container startup: migrate, seed when this is the demo, then serve.
# DEMO_MODE and render.yaml decide what "the demo" means; everything else
# (a plain production deploy of this same image) just migrates and serves.
set -e

flask db upgrade

if [ "${DEMO_MODE}" = "true" ]; then
  flask seed
fi

exec gunicorn --workers 1 --bind "0.0.0.0:${PORT:-10000}" run:app
