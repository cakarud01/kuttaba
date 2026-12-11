#!/usr/bin/env python3
"""FastAPI application entry point for the Kuttaba backend.

Exposes:
- `/`           root (basic service info)
- `/health`     liveness probe
- `/health/db`  readiness probe (verifies PostgreSQL connectivity)
- `/api/v1/`    versioned REST API (reserved)
"""

from __future__ import annotations

import logging
import os
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from .db import get_engine

logger = logging.getLogger("kuttaba")

APP_TITLE = "Kuttaba API"
APP_VERSION = "0.1.0"

# CORS: default to localhost web origin; override via CORS_ORIGINS env (comma-separated)
# Example: CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
_DEFAULT_ORIGINS = "http://localhost:3000,http://127.0.0.1:3000"
_raw = os.getenv("CORS_ORIGINS", _DEFAULT_ORIGINS)
CORS_ORIGINS = [o.strip() for o in _raw.split(",") if o.strip()]


def create_app() -> FastAPI:
    application = FastAPI(
        title=APP_TITLE,
        version=APP_VERSION,
        description="Kuttaba backend service (FastAPI)",
    )

    # CORS middleware (kept minimal; do not use "*" in production)
    try:
        from fastapi.middleware.cors import CORSMiddleware

        application.add_middleware(
            CORSMiddleware,
            allow_origins=CORS_ORIGINS,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    except Exception:
        # CORS is optional for the foundation skeleton; do not crash startup
        logger.warning("CORSMiddleware not available; continuing without CORS")

    @application.get("/")
    async def root() -> dict[str, Any]:
        return {
            "service": APP_TITLE,
            "version": APP_VERSION,
            "docs": "/docs",
            "health": "/health",
        }

    @application.get("/health")
    async def health() -> dict[str, Any]:
        return {"status": "ok", "service": APP_TITLE, "version": APP_VERSION}

    @application.get("/health/db")
    async def health_db() -> JSONResponse:
        try:
            engine = get_engine()
            with engine.connect() as conn:
                row = conn.execute(text("SELECT 1")).fetchone()
            if row is None:
                raise RuntimeError("unexpected empty result from SELECT 1")
            return JSONResponse(status_code=200, content={"status": "ok", "database": "connected"})
        except SQLAlchemyError as exc:
            logger.warning("Database health check failed: %s", exc)
            raise HTTPException(status_code=503, detail="database unavailable")
        except Exception as exc:  # noqa: BLE001
            logger.warning("Unexpected database health check error: %s", exc)
            raise HTTPException(status_code=503, detail="database unavailable")

    @application.get("/api/v1/ping")
    async def api_v1_ping() -> dict[str, Any]:
        return {"status": "ok", "version": "v1", "service": "api"}

    return application


app = create_app()
