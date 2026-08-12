# VibeStream Data Copilot

> AI-powered analytics copilot for VibeStream, turning SQL Server data into secure, evidence-backed insights.

## Overview

VibeStream Data Copilot is an internal analytics assistant for a music-streaming platform. It helps admins and data analysts ask questions in natural language, explore streaming performance, and receive grounded answers with charts and metric evidence.

## Problem

Music-streaming data can be difficult to explore quickly. Teams often need technical SQL knowledge to answer questions such as:

- Which artists are growing the fastest?
- Which playlists have the highest completion rate?
- Which genres are most frequently skipped?
- What changed in streaming behaviour this month?

## Solution

VibeStream Data Copilot converts natural-language questions into safe, approved analytics queries. It returns:

- Clear data insights
- Interactive charts
- Metric definitions and data sources
- Suggested follow-up questions
- Audit logs for traceability

## MVP Features

- Natural-language analytics chat
- SQL Server reporting database
- Artist, song, playlist, and streaming-performance dashboard
- Secure read-only data access
- Evidence-backed answers and charts
- Copilot query history

## Planned Architecture

```mermaid
flowchart TD
    A["VibeStream Operational Database"] --> B["ETL and Data Quality Checks"]
    B --> C["Read-only Analytics Layer"]
    D["AI Copilot"] --> E["Secure Analytics API"]
    C --> E
    E --> F["Dashboard, Charts, and Evidence"]

## Local API Development

### Prerequisites

- Python 3.11+
- Microsoft SQL Server
- Microsoft ODBC Driver 18 for SQL Server
- VibeStream database migration and seed data

### Setup

```powershell
git clone https://github.com/farhanfoxy/vibestream-data-copilot.git
cd vibestream-data-copilot

python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt

Copy-Item .env.example .env
```

Update `.env` with your local SQL Server credentials. Never commit this file.

Run the database scripts in this order:

1. `database/migrations/001_add_copilot_event_model.sql`
2. `database/seeds/001_seed_copilot_demo_data.sql`

The API account should use a dedicated SQL login mapped to the `vibestream_copilot_reader` database role.

### Run the API

```powershell
python -m uvicorn app.main:app --reload
```

Open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

### API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API availability |
| GET | `/api/v1/analytics/freshness` | Show dataset freshness |
| GET | `/api/v1/analytics/artists?limit=20` | Show artist performance |
| GET | `/api/v1/analytics/playlists?limit=20` | Show playlist performance |
| GET | `/api/v1/analytics/genres?limit=20` | Show genre engagement |

The `limit` parameter accepts values from `1` to `100`.

### Run Tests

```powershell
python -m pytest -q
```

### Security Boundaries

- API queries only approved views in the `analytics` schema.
- No endpoint accepts arbitrary SQL.
- Query parameters are validated and bounded.
- The API login cannot read or modify operational user tables.
- Database secrets remain in the ignored `.env` file.
- Production deployments should use validated TLS certificates and a secrets manager.