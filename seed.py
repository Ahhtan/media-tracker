from app.database import SessionLocal
from app.models.media_item import MediaItem
from app.models.tag import Tag

db = SessionLocal()

# Create tags
action = Tag(name="Action")
adventure = Tag(name="Adventure")
romance = Tag(name="Romance")
fantasy = Tag(name="Fantasy")
scifi = Tag(name="Sci-Fi")

db.add_all([action, adventure, romance, fantasy, scifi])
db.commit()

# Create media items
items = [
    MediaItem(title="One Piece", media_type="manga", status="reading", rating=10, progress="chapter 1100"),
    MediaItem(title="Naruto", media_type="manga", status="completed", rating=9),
    MediaItem(title="Atomic Habits", media_type="book", status="completed", rating=8, notes="Great book"),
    MediaItem(title="Spirited Away", media_type="anime", status="completed", rating=10),
    MediaItem(title="Tower of God", media_type="manhwa", status="reading", rating=8, progress="chapter 550"),
]

db.add_all(items)
db.commit()

# Assign tags
items[0].tags.extend([action, adventure])  # One Piece
items[1].tags.extend([action, adventure])  # Naruto
items[2].tags.append(fantasy)              # Atomic Habits - just as example
items[3].tags.extend([fantasy, adventure]) # Spirited Away
items[4].tags.extend([action, fantasy])    # Tower of God

db.commit()
db.close()

print("Database seeded successfully")