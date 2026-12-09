
from pydantic import BaseModel, Field, field_validator
from datetime import datetime


class Expense(BaseModel):

    id: int
    title: str
    category: str
    amount: float = Field(gt=0)
    date: str

    @field_validator("id")
    @classmethod
    def id_valid(cls, value):
        if value <= 0:
            raise ValueError("ID must be greater than 0")
        return value

    @field_validator("title")
    @classmethod
    def title_valid(cls, value):
        if len(value.strip()) == 0:
            raise ValueError("Title cannot be empty")
        return value

    @field_validator("category")
    @classmethod
    def category_valid(cls, value):

        allowed_categories = ["Food", "Travel", "Shopping", "Bills"]

        value = value.strip().title()

        if value not in allowed_categories:
            raise ValueError("Invalid category")

        return value

    @field_validator("date")
    @classmethod
    def date_valid(cls, value):

        try:
            datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format")
        return value
    
    





