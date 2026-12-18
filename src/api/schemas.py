from pydantic import BaseModel


class AddRequest(BaseModel):
    a: float
    b: float


class AddResponse(BaseModel):
    result: float
