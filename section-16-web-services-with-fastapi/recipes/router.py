from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from .models import Recipe, RecipeChange
from .store import load_recipes, save_recipes

router = APIRouter(prefix="/recipes")


def find_recipe(number: int):
    recipes = load_recipes()
    if number not in recipes:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipes


@router.get("")
def list_recipes(max_minutes: int | None = None):
    recipes = load_recipes()
    if max_minutes is not None:
        recipes = {
            number: recipe
            for number, recipe in recipes.items()
            if recipe["minutes"] <= max_minutes
        }
    return recipes


@router.post("", status_code=201)
def create_recipe(recipe: Recipe):
    recipes = load_recipes()
    number = 1
    while number in recipes:
        number += 1
    recipes[number] = recipe.model_dump()
    save_recipes(recipes)
    return {"number": number, **recipes[number]}


@router.get("/{number}")
def get_recipe(number: int, recipes: Annotated[dict, Depends(find_recipe)]):
    return recipes[number]


@router.patch("/{number}")
def change_recipe(
    number: int,
    change: RecipeChange,
    recipes: Annotated[dict, Depends(find_recipe)],
):
    recipes[number].update(change.model_dump(exclude_unset=True, exclude_none=True))
    save_recipes(recipes)
    return recipes[number]


@router.delete("/{number}", status_code=204)
def delete_recipe(number: int, recipes: Annotated[dict, Depends(find_recipe)]):
    del recipes[number]
    save_recipes(recipes)
