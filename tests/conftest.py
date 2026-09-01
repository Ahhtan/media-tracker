import os
 
# Set required env vars BEFORE any app import happens, since app.auth and
# app.database read them at import time.
os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("DATABASE_URL", "sqlite:///:memory:")
 
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker
 
from app.main import app
from app.database import Base, get_db
 
# Isolated in-memory SQLite DB, shared across connections for the life of
# one test (StaticPool keeps the same connection instead of opening a new
# empty DB each time, which is required for SQLite's :memory: mode).
engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
 
 
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
 
 
app.dependency_overrides[get_db] = override_get_db
 
 
@pytest.fixture(autouse=True)
def _fresh_db():
    """Create all tables before each test, drop them after, so tests never
    leak state into one another."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
 
 
@pytest.fixture
def client():
    return TestClient(app)
 
 
@pytest.fixture
def auth_headers(client):
    """Registers a fresh user, logs in, and returns Authorization headers
    ready to use in a request."""
    client.post(
        "/auth/register",
        json={"email": "tester@example.com", "password": "testpass123"},
    )
    resp = client.post(
        "/auth/login",
        data={"username": "tester@example.com", "password": "testpass123"},
    )
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
