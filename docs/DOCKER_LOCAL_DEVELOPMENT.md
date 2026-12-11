# Kuttaba — Docker Local Development Guide

This guide defines the expected local developer experience. Adapt service names, ports, and commands to the actual repository after auditing it.

## What runs in Docker

| Component | Local execution |
|---|---|
| Next.js website | Docker Compose service |
| FastAPI backend | Docker Compose service |
| PostgreSQL | Docker Compose service with persistent volume |
| Flutter Android app | Usually run from host VS Code/terminal; connects to Docker API |
| Android emulator | Host Android Studio/emulator, not normally a Compose service |

## First-time setup

```bash
cp .env.example .env
docker compose up --build
```

Inspect status and logs:

```bash
docker compose ps
docker compose logs -f web
docker compose logs -f api
docker compose logs -f db
```

Stop services while retaining database data:

```bash
docker compose down
```

Start again:

```bash
docker compose up -d
```

## Networking notes

- Containers reach one another using Compose service names. For example, the API database host should be `db`, not `localhost`.
- The browser on the developer's computer reaches published services through `localhost` and the configured host port.
- Android emulator networking differs from container networking. For the standard Android Emulator, a service published on the development host is commonly reached at `10.0.2.2:<API_PORT>`.
- A physical Android device should use the development computer's LAN IP and a reachable port.
- Configure CORS for the actual web origin(s); do not use unrestricted CORS in production.

## Data persistence and reset

PostgreSQL must use a named Docker volume so data survives container recreation and `docker compose down`.

Warning: `docker compose down -v` deletes named volumes and therefore can delete the local database. Use only when intentionally resetting local data.

## Required repository files

- `docker-compose.yml` or `compose.yaml`
- Backend Dockerfile
- Web Dockerfile
- `.dockerignore` files
- `.env.example` containing placeholders only
- Documentation for migrations and optional seed data

Do not copy production credentials into `.env.example`. Do not commit `.env`.

## Continue implementation task

Ask Continue to inspect existing Docker configuration before making changes. It must preserve working configuration, identify port conflicts, verify health checks, and test that web and API can communicate with PostgreSQL. It must report exact commands that were actually tested.
