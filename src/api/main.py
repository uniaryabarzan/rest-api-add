from fastapi import FastAPI
from src.api.schemas import AddRequest, AddResponse
from src.domain.calculator import add

app = FastAPI(
    title="Phase 1 - Addition API",
    description="Minimal API demonstrating separation between domain logic and HTTP transport.",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/add", response_model=AddResponse)
def add_numbers(payload: AddRequest) -> AddResponse:
    total = add(payload.a, payload.b)
    return AddResponse(result=total)
