from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal, get_db
from app.models.tag import Tag
from app.models.media_item import MediaItem
from app.schemas.tag import TagCreate, TagOut

router = APIRouter(prefix="/tags", tags=["Tags"])


@router.post("/", response_model=TagOut, status_code=201)
def create_tag(data: TagCreate, db: Session = Depends(get_db)):
    existing = db.query(Tag).filter(Tag.name == data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Tag already exists")
    tag = Tag(name=data.name)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag

@router.post("/{tag_id}/media/{item_id}", status_code=204)
def add_tag_to_item(tag_id: int, item_id: int, db: Session = Depends(get_db)):
    tag = db.get(Tag, tag_id)
    item = db.get(MediaItem, item_id)
    if not tag or not item:
        raise HTTPException(status_code=404, detail="Tag or item not found")
    item.tags.append(tag)
    db.commit()

@router.get("/", response_model=list[TagOut])
def get_all_tags(db: Session = Depends(get_db)):
    return db.query(Tag).all()

@router.delete("/{tag_id}/media/{item_id}", status_code=204)
def remove_tag_from_item(tag_id: int, item_id: int, db: Session = Depends(get_db)):
    tag = db.get(Tag, tag_id)
    item = db.get(MediaItem, item_id)
    if not tag or not item:
        raise HTTPException(status_code=404, detail="Tag or item not found")
    item.tags.remove(tag)
    db.commit()