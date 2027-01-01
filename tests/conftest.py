
import os

import pytest
from dotenv import load_dotenv
load_dotenv(".env.test")
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from uuid import uuid4

from app.database import Base, get_db
from app.main import app

from app.models.user import User
from app.models.flight import Flight
from app.models.booking import Booking

from app.services.security import hash_password, create_access_token



TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")

if not TEST_DATABASE_URL:
    raise RuntimeError("TEST_DATABASE_URL is missing from .env")


test_engine = create_engine(TEST_DATABASE_URL)

Base.metadata.create_all(bind=test_engine)


@pytest.fixture
def client():

    connection = test_engine.connect()
    transaction = connection.begin()

    TestingSessionLocal = sessionmaker(
        bind=connection,
        autoflush=False,
        autocommit=False,
        join_transaction_mode="create_savepoint"
    )

    db = TestingSessionLocal()

    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            app.state.testing_db = db
            yield test_client

    finally:
        app.dependency_overrides.pop(get_db, None)

        if hasattr(app.state, "testing_db"):
            del app.state.testing_db

        db.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def admin_headers(client):

    db = app.state.testing_db

    admin = User(
        name="Test Admin",
        email=f"admin_{uuid4().hex}@example.com",
        hashed_password=hash_password("Admin123"),
        role="admin"
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)

    token = create_access_token(
        data={
            "sub": str(admin.id),
            "role": "admin"
        }
    )

    return {
        "Authorization": f"Bearer {token}"
    }