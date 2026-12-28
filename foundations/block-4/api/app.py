import os
import time
from contextlib import asynccontextmanager
from typing import Any

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()


def get_database_url() -> str:
    raw = os.getenv("DATABASE_URL", "").strip()
    if not raw:
        raise RuntimeError("DATABASE_URL environment variable is not set.")
    if raw.startswith("postgres://"):
        return raw.replace("postgres://", "postgresql://", 1)
    return raw


def get_allowed_origins() -> list[str]:
    raw = os.getenv(
        "FRONTEND_ORIGIN",
        "http://localhost:3000,http://127.0.0.1:3000",
    )
    origins = [origin.strip().rstrip("/") for origin in raw.split(",") if origin.strip()]
    return origins or ["http://localhost:3000"]


def get_connection() -> psycopg.Connection[Any]:
    # prepare_threshold=None ensures compatibility with Supabase Transaction Pooler (PgBouncer)
    return psycopg.connect(
        get_database_url(),
        connect_timeout=5,
        prepare_threshold=None,
    )


def ensure_schema_and_seed() -> None:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS greetings (
                    id SERIAL PRIMARY KEY,
                    message TEXT NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                );
                """
            )
            cur.execute(
                """
                INSERT INTO greetings (message)
                SELECT 'Hello world from Postgres!'
                WHERE NOT EXISTS (SELECT 1 FROM greetings);
                """
            )
        conn.commit()


@asynccontextmanager
async def lifespan(_: FastAPI):
    max_attempts = 10
    for attempt in range(1, max_attempts + 1):
        try:
            ensure_schema_and_seed()
            break
        except Exception as exc:
            if attempt == max_attempts:
                print(f"[startup] Database not ready after {max_attempts} attempts: {exc}")
                break
            print(f"[startup] Waiting for database (attempt {attempt}/{max_attempts}): {exc}")
            time.sleep(2)
    yield


app = FastAPI(
    title="Block 4 Hello World API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_credentials=False,
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, Any]:
    return {
        "service": "block-4-api",
        "status": "running",
        "endpoints": ["/health", "/api/greeting", "/docs"],
    }


@app.get("/health")
def health() -> dict[str, str]:
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()
        return {"status": "ok", "database": "connected"}
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database connection failed: {exc}",
        ) from exc


@app.get("/api/greeting")
def get_greeting() -> dict[str, Any]:
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id, message, created_at
                    FROM greetings
                    ORDER BY id ASC
                    LIMIT 1;
                    """
                )
                row = cur.fetchone()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Could not read from database: {exc}",
        ) from exc

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="No rows found in greetings table.",
        )

    return {
        "id": row[0],
        "message": row[1],
        "created_at": row[2].isoformat(),
        "source": "postgres",
    }
