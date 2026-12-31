# One image, one Render web service: Flask serves both the JSON API and
# the built React app (see app/__init__.py's static/SPA-fallback route).
# See docs/decisions/0037-portfolio-demo-mode.md.

# ---------------------------------------------------------------------------
# Stage 1: build the React app. VITE_API_URL is read at build time and
# inlined into the bundle (frontend/README.md) — "/api" is correct because
# the backend below serves both from the same origin.
# ---------------------------------------------------------------------------
FROM node:22-slim AS frontend-build

WORKDIR /frontend

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci

COPY frontend/ ./
ENV VITE_API_URL=/api
RUN npm run build

# ---------------------------------------------------------------------------
# Stage 2: the Flask app, gunicorn, and the build from stage 1.
# ---------------------------------------------------------------------------
FROM python:3.11-slim AS backend

ENV FLASK_APP=run.py \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY migrations/ migrations/
COPY run.py ./
COPY docker-entrypoint.sh ./
RUN chmod +x docker-entrypoint.sh

COPY --from=frontend-build /frontend/dist/ frontend/dist/

# Writable by the app user: the demo's SQLite file, uploaded images, and
# demo_reset.txt (app/services/demo_reset.py) all live under instance/ or
# uploads/, both created on startup by app/__init__.py / app/config.py.
RUN useradd --create-home appuser \
    && mkdir -p instance uploads/products \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 10000
ENTRYPOINT ["./docker-entrypoint.sh"]
