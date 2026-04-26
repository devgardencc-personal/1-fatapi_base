from fastapi import FastAPI, status
from pydantic import BaseModel, Field
from datetime import datetime, timezone

app = FastAPI(title="Sample", description="Core MVP Sample API", version="1.0.0")


class RegisterRequest(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Имя пользователя",
        examples=["Jonh"],
    )


class RegisterResponse(BaseModel):
    name: str
    created_at: datetime


class HealthResponse(BaseModel):
    status: str
    timestamp: datetime


@app.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check() -> HealthResponse:
    return HealthResponse(status="ok", timestamp=datetime.now(timezone.utc))


@app.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Users"],
)
async def register(user: RegisterRequest) -> RegisterResponse:
    current_time = datetime.now(timezone.utc)

    return RegisterResponse(name=user.name, created_at=current_time)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
