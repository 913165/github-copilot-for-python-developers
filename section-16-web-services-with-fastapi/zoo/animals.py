from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/animals", tags=["animals"])

animals = {"Lion": "meat", "Penguin": "fish"}


@router.get("")
def list_animals():
    return list(animals)


@router.get("/{name}")
def get_animal(name: str):
    if name not in animals:
        raise HTTPException(status_code=404, detail="Animal not found")
    return {"name": name, "food": animals[name]}
