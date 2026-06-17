from fastapi import APIRouter, Depends, HTTPException
from fastapi import Query
from sqlalchemy.orm import Session
from app.database import SessionLocal, get_db
from app.models.tag import Tag
from app.schemas.media_item import MediaItemCreate, MediaItemOut, MediaItemUpdate
from app.models.media_item import MediaItem
from sqlalchemy import asc, desc
from app.auth import get_current_user_id


router = APIRouter(prefix="/media", tags=["Media Items"])



@router.post("/", response_model=MediaItemOut, status_code=201)
def create_media_item(data: MediaItemCreate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    item = MediaItem(**data.model_dump(), user_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=list[MediaItemOut])
def get_all(
    db: Session = Depends(get_db),
    status: str | None = Query(None),
    media_type: str | None = Query(None),
    search: str | None = Query(None),
    skip: int = Query(0),
    limit: int = Query(20),
    sort_by: str | None = Query(None),
    order: str = Query("asc"),
    tag: str | None = Query(None),
    user_id: int = Depends(get_current_user_id)
):
    query = db.query(MediaItem)
    query = query.filter(MediaItem.user_id == user_id)
    if status:
        query = query.filter(MediaItem.status == status)
    if media_type:
        query = query.filter(MediaItem.media_type == media_type)
    if search:
        query = query.filter(MediaItem.title.ilike(f"%{search}%"))
    if tag:
        query = query.join(MediaItem.tags).filter(Tag.name == tag)
    if sort_by and hasattr(MediaItem, sort_by):
        column = getattr(MediaItem, sort_by)
        query = query.order_by(desc(column) if order == "desc" else asc(column))
    return query.offset(skip).limit(limit).all()

@router.get("/{item_id}", response_model=MediaItemOut)
def get_one(item_id: int, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    item = db.query(MediaItem).filter(MediaItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if item.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorised")
    return item

@router.patch("/{item_id}", response_model=MediaItemOut)
def update_media_item(item_id: int, data: MediaItemUpdate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    item = db.query(MediaItem).filter(MediaItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if item.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorised")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}", status_code=204)
def delete_media_item(item_id: int, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    item = db.query(MediaItem).filter(MediaItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if item.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorised")
    db.delete(item)
    db.commit()
