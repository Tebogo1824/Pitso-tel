# Pitso-tel

Telegram AI-assistant service.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)

## Set up

Install the application and development dependencies from the lockfile:

```powershell
uv sync --locked --extra dev
```

## Configuration

Settings are read from environment variables prefixed with `PITSO_TEL_` or from
a local `.env` file. To start from the example:

```powershell
Copy-Item .env.example .env
```

| Variable | Default | Description |
| --- | --- | --- |
| `PITSO_TEL_APP_NAME` | `Pitso-tel API` | FastAPI application title |
| `PITSO_TEL_ENVIRONMENT` | `development` | Deployment environment name |

## Run the API

```powershell
uv run uvicorn app.main:app --reload
```

The service listens at <http://127.0.0.1:8000>. The health endpoint is
<http://127.0.0.1:8000/health> and returns `{"status":"ok"}`.

## Run tests

```powershell
uv run --locked pytest
```

## Lint

```powershell
uv run --locked ruff check .
```
