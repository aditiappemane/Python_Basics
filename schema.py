from pydantic import BaseModel, Field, field_validator
from typing import Optional

class ItemBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    price: float = Field(..., gt=0)
    description: Optional[str] = Field(None, max_length=200)

    @field_validator("name")
    def name_cannot_be_test(cls, v):
        if v.lower() == "test":
            raise ValueError("Name cannot be 'test'")
        return v


class ItemCreate(ItemBase):
    pass


class ItemResponse(ItemBase):
    id: int

    class Config:
        orm_mode = True
