from pydantic import BaseModel, Field


class Recipe(BaseModel):
    title: str = Field(min_length=2, max_length=60)
    minutes: int = Field(ge=1, le=300)
    ingredients: list[str] = Field(min_length=1)


class RecipeChange(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=60)
    minutes: int | None = Field(default=None, ge=1, le=300)
    ingredients: list[str] | None = Field(default=None, min_length=1)
