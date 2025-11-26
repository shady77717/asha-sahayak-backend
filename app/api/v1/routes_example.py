from fastapi import APIRouter

from app.schemas.example import Example

router = APIRouter()

@router.get("/example", response_model=Example)
def get_example():
    return Example(id=1, name="Sample item", active=True)
