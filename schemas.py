from typing import Optional
from pydantic import BaseModel, Field

# Shared properties
class ItemBase(BaseModel):
    name: str = Field(..., title="Name of the item", max_length=128)
    description: Optional[str] = Field(None, title="Detailed description", max_length=1024)
    price: float = Field(0.0, ge=0, title="Price in USD")
    in_stock: bool = Field(True, title="Availability flag")

# Model used when creating
class ItemCreate(ItemBase):
    # All fields from ItemBase; name and price enforced
    pass

# For updates, make fields optional
class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=128)
    description: Optional[str] = Field(None, max_length=1024)
    price: Optional[float] = Field(None, ge=0)
    in_stock: Optional[bool] = None

# Response model
class ItemRead(ItemBase):
    id: int

    class Config:
        orm_mode = True
