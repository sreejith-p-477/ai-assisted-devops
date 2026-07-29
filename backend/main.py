from fastapi import FastAPI

app = FastAPI(title="User Info API", version="1.0.0")

MOCK_USER_INFO = {
    "id": "usr_12345",
    "username": "johndoe",
    "email": "john.doe@example.com",
    "full_name": "John Doe",
    "role": "developer",
    "status": "active",
    "created_at": "2024-01-15T10:30:00Z",
}


@app.get("/api/get-user-info")
def get_user_info():
    """Return mock user information."""
    return MOCK_USER_INFO


@app.get("/health")
def health():
    return {"status": "ok"}
