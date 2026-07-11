from pydantic import BaseModel, Field

class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=20)
    password: str = Field(..., min_length=4)
    secret_question: str = Field(..., min_length=2)
    secret_answer: str = Field(..., min_length=1)
    quiz_type: str
    client_tiles: list[str] = Field(..., min_items=9, max_items=9)
    selected_indices: list[int]

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=20)
    password: str = Field(..., min_length=4)
