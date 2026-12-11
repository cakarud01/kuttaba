# Kuttaba — Local Development (Docker)

This guide is the source of truth for running Kuttaba locally. It matches the
actual implementation in this repository — do not invent commands.

## Prerequisites

- Docker Desktop (or Docker Engine + Compose v2)
- No host Node/Python required for the Docker-based stack
- Flutter SDK (only for the mobile app, host-side; NOT in Docker)

## Files at a glance

| File | Purpose |
|---|---|
| `docker-compose.yml` | Orchestrates `db`, `api`, `web` |
| `backend/Dockerfile` | Builds the FastAPI service image |
| `backend/app/main.py` | FastAPI app entry (`/health`, `/health/db`, `/api/v1/ping`) |
| `backend/app/db.py` | SQLAlchemy engine factory (reads `DATABASE_URL`) |
| `backend/requirements.txt` | Python dependencies (FastAPI, SQLAlchemy, psycopg2, uvicorn) |
| `web/Dockerfile` | Multi-stage build of the Next.js app |
| `web/app/page.tsx` | Home page showing API reachability |
| `.env.example` | Placeholders only — copy to `.env` |
| `.env` | Real local values — **gitignored, never commit** |

## First-time setup

```bash
cp .env.example .env
# edit .env — set POSTGRES_PASSWORD and DATABASE_URL password to match.
docker compose up --build
```

Verify all services are up and healthy:

```bash
docker compose ps
```

Expected: `db`, `api`, `web` all `running (healthy)`.

## Expected endpoints (from your browser)

- Web:          http://localhost:3000
- API root:     http://localhost:8000/
- API health:   http://localhost:8000/health
- DB readiness: http://localhost:8000/health/db
- OpenAPI docs: http://localhost:8000/docs
- API v1 ping:  http://localhost:8000/api/v1/ping

## Logs

```bash
docker compose logs -f db
docker compose logs -f api
docker compose logs -f web
```

## Stop services (retains data)

```bash
docker compose down
```

Restart later:

```bash
docker compose up -d
```

> `docker compose down` does NOT delete the `kuttaba_postgres_data` volume.

## Reset database (DESTRUCTIVE — deletes local data)

Only when intentionally resetting local data:

```bash
docker compose down -v      # deletes the volume and all local data
docker compose up --build
```

> **Do not** run `down -v` casually. It permanently deletes the local database.

## Migrations

Alembic is not wired yet (Phase 1 foundation). When migrations are introduced,
they will live under `backend/alembic/` and be run inside the API container, e.g.:

```bash
docker compose exec api alembic upgrade head
```

## Seed

No seed data is shipped yet. When a seed is added, it will be run inside the API
container, e.g.:

```bash
docker compose exec api python -m app.seed
```

## Flutter mobile connectivity

The Flutter app is **not** in Docker. From VS Code or a host terminal:

```bash
flutter run
```

The app must reach the API through an address the device can resolve:

| Client | API base URL |
|---|---|
| Android emulator (host machine) | `http://10.0.2.2:8000` |
| Physical Android device | `http://<host-lan-ip>:8000` (e.g. `http://192.168.1.42:8000`) |
| Flutter web (browser) | `http://localhost:8000` |

Do **not** hardcode `localhost` in the Flutter app — on an emulator it points to
the emulator itself, not your machine.

CORS is configured for `http://localhost:3000` and `http://127.0.0.1:3000` by
default. Add your Flutter web origin explicitly if you need browser calls from it.

## Port conflicts

Default host ports: web `3000`, API `8000`, DB `5432`, all bound to `127.0.0.1`.
Change `WEB_PORT` / `API_PORT` / `DB_PORT` in `.env` to avoid conflicts.
