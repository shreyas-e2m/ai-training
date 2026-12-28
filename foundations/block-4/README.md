# Block 4 — Hello World Full-Stack App

A minimal full-stack app in `foundations/block-4/`:

- **Frontend** (`frontend/`): Static HTML/CSS/JS app that calls the backend API (`GET /api/greeting`) and displays the row returned from Postgres.
- **API** (`api/`): Python FastAPI backend that connects to Postgres (`DATABASE_URL`), ensures the `greetings` table and seed row exist on startup, and serves `GET /health` and `GET /api/greeting`.
- **Database** (`db/init.sql`): Postgres 16 seeded with one row in `greetings` (`"Hello world from Postgres!"`).

## Live Public URLs

Update these after deploying:

- **Frontend (Vercel):** `https://ai-training-frontend-ebgeq2i7b-a-d31d.vercel.app/`
- **API (Railway):** `https://ai-training-production.up.railway.app/`
- **API Greeting Endpoint:** `https://ai-training-production.up.railway.app/greeting`
- **API Health Endpoint:** `https://ai-training-production.up.railway.app/health`

## Folder Structure

```text
foundations/block-4/
├── .env.example          # Template listing all required environment variables
├── .gitignore
├── compose.yaml          # Starts db (Postgres), api (FastAPI), and frontend (Nginx)
├── README.md
├── db/
│   └── init.sql          # Creates greetings table and inserts 1 row
├── api/
│   ├── app.py            # FastAPI server reading 1 row from Postgres
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
└── frontend/
    ├── index.html
    ├── styles.css
    ├── app.js
    ├── config.js         # Local fallback (overwritten by Docker/Vercel)
    ├── build.mjs         # Zero-dependency build script for Vercel
    ├── vercel.json
    ├── nginx.conf
    ├── 40-env.sh         # Injects API_URL at Docker container startup
    ├── Dockerfile
    └── .dockerignore
```

## Run Locally with Docker Compose (One Command)

### Prerequisites

- Docker Desktop installed and running

### Steps

1. Open a terminal in `foundations/block-4/`:

   ```bash
   cd foundations/block-4
   ```

2. (Optional) Copy `.env.example` to `.env` if you want to customize ports or credentials:

   ```bash
   cp .env.example .env
   ```

   On PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   > `compose.yaml` includes safe local defaults, so step 2 is optional. Never commit `.env`.

3. Build and start Postgres, the API, and the frontend:

   ```bash
   docker compose up --build
   ```

4. Open the app:

   - **Frontend:** http://localhost:3000
   - **API greeting:** http://localhost:8000/api/greeting
   - **API health check:** http://localhost:8000/health
   - **API docs (Swagger UI):** http://localhost:8000/docs

5. Stop everything when done:

   ```bash
   docker compose down
   ```

   To also wipe the local Postgres volume (forces `db/init.sql` to run fresh):

   ```bash
   docker compose down -v
   ```

## Environment Variables

See [`.env.example`](./.env.example) for the complete list of variables:

| Variable | Used by | Purpose |
| --- | --- | --- |
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`, `POSTGRES_PORT` | `compose.yaml` | Local Postgres container configuration |
| `DATABASE_URL` | `api` | Postgres connection URI (local Docker, Railway Postgres, or Supabase) |
| `PORT` / `API_PORT` | `api` | Listening port (`PORT` is injected automatically by Railway) |
| `FRONTEND_ORIGIN` | `api` | Allowed CORS origin(s), comma-separated (no trailing slash) |
| `API_URL` | `frontend` | Public API base URL called by the browser (no trailing slash) |
| `FRONTEND_PORT` | `compose.yaml` | Local port mapped to Nginx (`3000`) |
| `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY` | optional | Supabase project credentials if using Supabase SDK/APIs |
| `OPENROUTER_API_KEY`, `OPENROUTER_MODEL`, `OPENAI_API_KEY` | optional | LLM provider keys reserved for upcoming AI blocks |

## Deploy to Production

### 1. Database (Choose Railway Postgres or Supabase)

**Option A — Railway Postgres**
1. Create a new project on Railway and add a **PostgreSQL** database service.
2. Copy its connection URL (`DATABASE_URL`).

**Option B — Supabase**
1. Create a new project on Supabase.
2. Go to **Connect** (or **Project Settings → Database → Connection string → URI**) and copy the **Transaction Pooler** or **Session Pooler** URI (replace `[YOUR-PASSWORD]` and include `?sslmode=require`).
3. The API automatically creates the `greetings` table and inserts one row on startup, or you can run [`db/init.sql`](./db/init.sql) in the Supabase **SQL Editor**.

### 2. API on Railway

1. In your Railway project, add a new service from your GitHub repo (`shreyas-e2m/ai-training`).
2. Set **Root Directory** to `foundations/block-4/api` (Railway will detect `Dockerfile`).
3. In the API service **Variables**, add:
   - `DATABASE_URL` = your Railway Postgres reference (`${{Postgres.DATABASE_URL}}`) or Supabase URI
   - `FRONTEND_ORIGIN` = your Vercel URL (e.g. `https://<your-vercel-project>.vercel.app`, no trailing slash) — set a temporary value first and update after Vercel deploys
4. Under **Settings → Networking**, click **Generate Domain**.
5. Verify `https://<your-railway-api>.up.railway.app/health` and `/api/greeting`.

### 3. Frontend on Vercel

1. Go to Vercel → **Add New → Project** and import `shreyas-e2m/ai-training`.
2. Set **Root Directory** to `foundations/block-4/frontend`.
3. `vercel.json` automatically sets:
   - **Build Command:** `node build.mjs`
   - **Output Directory:** `dist`
4. In **Environment Variables**, add:
   - `API_URL` = `https://<your-railway-api>.up.railway.app` (no trailing slash)
5. Click **Deploy**.
6. Copy the generated Vercel URL and update `FRONTEND_ORIGIN` on Railway (then redeploy the Railway API service so CORS allows your Vercel domain).
7. Paste your live public URLs into the **Live Public URLs** section at the top of this README.
