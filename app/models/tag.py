from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.media_item import media_item_tags
from app.database import Base

class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False, index=True)

    media_items = relationship("MediaItem", secondary=media_item_tags, back_populates="tags")