# User Info API

FastAPI backend that serves mock user information.

## Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/get-user-info` | Returns mock user info |
| GET | `/health` | Health check |
| GET | `/docs` | Interactive API docs (Swagger) |

### Example

```bash
curl http://localhost:8000/api/get-user-info
```
