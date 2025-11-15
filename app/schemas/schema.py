from pydantic import BaseModel

class Question(BaseModel):
    question: str
    filename: str | None = None 