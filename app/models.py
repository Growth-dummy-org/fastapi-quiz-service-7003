from pydantic import BaseModel


class Quiz(BaseModel):
    id: int
    name: str
    done: bool = False
    rating: str | None = None
