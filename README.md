# Personal Media Tracker API

A RESTful API for tracking personal media consumption — manga, books, anime, manhwa, novels, and more.

Built with FastAPI, PostgreSQL, SQLAlchemy, and Alembic.

## Features

- Create, read, update, and delete media entries
- Tag system with many-to-many relationships
- Filter by status, media type, and tags
- Search by title
- Sort by any field
- Pagination
- Input validation

## Tech Stack

- **FastAPI** — API framework
- **PostgreSQL** — Database
- **SQLAlchemy** — ORM
- **Alembic** — Database migrations
- **Pydantic** — Data validation

## Setup

1. Clone the repository

2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Create a PostgreSQL database called `media_tracker`

5. Create a `.env` file in the project root, put the following, change 'yourpassword' accordingly
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/media_tracker

6. Run migrations
alembic upgrade head

7. (Optional) Seed the database with sample data
python seed.py

8. Start the server
uvicorn app.main:app --reload

## API Documentation

Visit `http://localhost:8000/docs` for the interactive Swagger UI.

## Endpoints

### Media Items
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /media | List all media items |
| POST | /media | Create a media item |
| GET | /media/{id} | Get a media item |
| PATCH | /media/{id} | Update a media item |
| DELETE | /media/{id} | Delete a media item |

### Tags
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tags | List all tags |
| POST | /tags | Create a tag |
| POST | /tags/{tag_id}/media/{item_id} | Add tag to media item |
| DELETE | /tags/{tag_id}/media/{item_id} | Remove tag from media item |

### Query Parameters
| Parameter | Description | Example |
|-----------|-------------|---------|
| status | Filter by status | ?status=reading |
| media_type | Filter by type | ?media_type=manga |
| search | Search by title | ?search=naruto |
| tag | Filter by tag | ?tag=Action |
| sort_by | Sort by field | ?sort_by=rating |
| order | Sort order | ?order=desc |
| skip | Pagination offset | ?skip=20 |
| limit | Results per page | ?limit=10 |