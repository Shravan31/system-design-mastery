# URL Shortener

A practical URL-shortening service built incrementally while applying the System Design concepts in this repository.

## Current implementation milestone

The first vertical slice provides:
- `POST /v1/url/create`: validate an HTTP(S) URL, generate a random 12-character Base62 code, persist it, and return **201 Created**.
- `GET /{short_code}`: look up the mapping and return **302 Found**.
- PostgreSQL as the source of truth.
- A local SQLite-backed automated test suite.
- Docker Compose for local PostgreSQL.

## Run locally

Requirements: Python 3.12+ and Docker Compose.

```bash
cd projects/url-shortener
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
docker compose up -d postgres
uvicorn app.main:app --reload
```

The API is available at `http://localhost:8000`; interactive API docs are at `http://localhost:8000/docs`.

Run tests:

```bash
pytest -q
```

Configuration is read from environment variables. See [`.env.example`](.env.example). Defaults are intended for the local Docker Compose database.

## API contract

### Create a short URL

`POST /v1/url/create`

Request:

```json
{ "long_url": "https://example.com/articles/42" }
```

Success (**201**):

```json
{
  "short_code": "a1B2c3D4e5F6",
  "long_url": "https://example.com/articles/42",
  "short_url": "http://localhost:8000/a1B2c3D4e5F6"
}
```

Invalid request: **400**. A short code collision is protected by the database unique constraint and retried up to three times.

### Redirect

`GET /{short_code}`

- **302 Found** with the original URL in the `Location` header when the code exists.
- **404 Not Found** when it does not.

## Data model

`url_mappings` stores:
- `id`: primary key.
- `short_code`: unique, indexed, 12-character generated code.
- `long_url`: destination URL.

For this first milestone, SQLAlchemy creates the table at application startup. A migration tool will be introduced when schema evolution becomes necessary.

## Architecture and deliberate limitations

Client → FastAPI → PostgreSQL. PostgreSQL is the source of truth. Redis, CDN, authentication, rate limiting, expiry, custom aliases, analytics, and production migration/observability workflows are deliberately deferred until the basic service is running and tested.

- The database unique constraint is authoritative for collision handling.
- A successful create response is returned only after the database commit.
- Redirects use 302 because destinations may change.
- The current implementation is a learning baseline, not production-hardened. In particular, connection-pool sizing, migration management, abuse controls, structured observability, and deployment security remain future work.

## Design review questions

- What assumptions did I make?
- What is the critical request or event path?
- What fails first as traffic grows 10x?
- What data can be stale, and for how long?
- How does the system recover from partial failure?
- Which parts are intentionally simple for this learning project?
