from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List

from schemas import ItemCreate, ItemResponse
from models import Item
from database import get_db
from dependencies import get_current_user

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/", response_model=ItemResponse)
async def create_item(
    item: ItemCreate,
    db: AsyncSession = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    new_item = Item(**item.dict())
    db.add(new_item)
    await db.commit()
    await db.refresh(new_item)
    return new_item


@router.get("/", response_model=List[ItemResponse])
async def list_items(
    limit: int = Query(10, gt=1, le=100),
    offset: int = 0,
    search: Optional[str] = None,
    sort: Optional[str] = "price",
    db: AsyncSession = Depends(get_db),
):
    stmt = select(Item)

    if search:
        stmt = stmt.where(Item.name.contains(search))

    if sort == "price":
        stmt = stmt.order_by(Item.price)
    else:
        stmt = stmt.order_by(Item.name)

    stmt = stmt.limit(limit).offset(offset)

    result = await db.execute(stmt)
    return result.scalars().all()


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int, db: AsyncSession = Depends(get_db)):
    item = await db.get(Item, item_id)
    if not item:
        raise HTTPException(404, "Item not found")
    return item
