from pydantic import BaseModel

class Example(BaseModel):
    id: int
    name: str
    active: bool = True
