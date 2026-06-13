# app\schemas\media_item.py
from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime
from app.schemas.tag import TagOut


class MediaItemCreate(BaseModel):
    title: str
    media_type: Literal["manga", "book", "anime", "manhwa", "novel"]
    status: Literal["planned", "reading", "watching", "completed", "dropped"] = "planned"
    rating: Optional[int] = None
    progress: Optional[str] = None
    notes: Optional[str] = None

class MediaItemOut(BaseModel):
    id: int
    title: str
    media_type: Literal["manga", "book", "anime", "manhwa", "novel"]
    status: Literal["planned", "reading", "watching", "completed", "dropped"]
    rating: Optional[int]
    tags: list[TagOut] = []
    progress: Optional[str]
    notes: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class MediaItemUpdate(BaseModel):
    title: Optional[str] = None
    media_type: Optional[Literal["manga", "book", "anime", "manhwa", "novel"]] = None
    status: Optional[Literal["planned", "reading", "watching", "completed", "dropped"]] = None
    rating: Optional[int] = None
    progress: Optional[str] = None
    notes: Optional[str] = None