from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_session
from app.main import create_app


def build_test_client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    factory = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    application = create_app(session_factory=factory, base_url="http://testserver")
    application.dependency_overrides = {}

    def override_session():
        yield from get_session(factory)

    # Override the dependency used by the application with the test database.
    for route in application.routes:
        if getattr(route, "path", None) in ("/v1/url/create", "/{short_code}"):
            for dependency in getattr(route, "dependant", ()).dependencies:
                if getattr(dependency.call, "__name__", "") == "database_session":
                    application.dependency_overrides[dependency.call] = override_session

    return TestClient(application), engine


def test_create_and_redirect_url():
    client, engine = build_test_client()
    try:
        response = client.post(
            "/v1/url/create",
            json={"long_url": "https://example.com/articles/42"},
        )
        assert response.status_code == 201
        body = response.json()
        assert len(body["short_code"]) == 12
        assert body["long_url"] == "https://example.com/articles/42"
        assert body["short_url"] == f"http://testserver/{body['short_code']}"

        redirect = client.get(f"/{body['short_code']}", follow_redirects=False)
        assert redirect.status_code == 302
        assert redirect.headers["location"] == "https://example.com/articles/42"
    finally:
        engine.dispose()


def test_invalid_url_returns_400():
    client, engine = build_test_client()
    try:
        response = client.post(
            "/v1/url/create",
            json={"long_url": "not-a-valid-http-url"},
        )
        assert response.status_code == 400
    finally:
        engine.dispose()


def test_unknown_short_code_returns_404():
    client, engine = build_test_client()
    try:
        response = client.get("/doesnotexist")
        assert response.status_code == 404
    finally:
        engine.dispose()
