from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from database import Base, engine
import models, schemas
from dependencies import get_db_session, verify_token, request_logger
from exceptions import ItemNotFound

# Ensure tables exist (simple init)
Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/", response_model=List[schemas.ItemRead], summary="List all items")
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db_session)):
    items = db.query(models.Item).offset(skip).limit(limit).all()
    return items

@router.get("/{item_id}", response_model=schemas.ItemRead, summary="Get item by ID")
def read_item(item_id: int, db: Session = Depends(get_db_session)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise ItemNotFound(item_id)
    return item

@router.post("/", response_model=schemas.ItemRead, status_code=status.HTTP_201_CREATED, summary="Create item")
def create_item(item_in: schemas.ItemCreate, db: Session = Depends(get_db_session), token: str = Depends(verify_token)):
    item = models.Item(
        name=item_in.name,
        description=item_in.description,
        price=item_in.price,
        in_stock=item_in.in_stock,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.put("/{item_id}", response_model=schemas.ItemRead, summary="Update existing item")
def update_item(item_id: int, item_update: schemas.ItemUpdate, db: Session = Depends(get_db_session), token: str = Depends(verify_token)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise ItemNotFound(item_id)
    # apply updates if provided
    if item_update.name is not None:
        item.name = item_update.name
    if item_update.description is not None:
        item.description = item_update.description
    if item_update.price is not None:
        item.price = item_update.price
    if item_update.in_stock is not None:
        item.in_stock = item_update.in_stock

    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete item")
def delete_item(item_id: int, db: Session = Depends(get_db_session), token: str = Depends(verify_token)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise ItemNotFound(item_id)
    db.delete(item)
    db.commit()
    # 204 No Content means empty body
    return None
