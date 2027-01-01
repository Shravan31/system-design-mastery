import secrets
import string
from contextlib import asynccontextmanager
from typing import Callable

from fastapi import Depends, FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from app.config import BASE_URL, DATABASE_URL
from app.database import Base, build_engine, build_session_factory, get_session
from app.models import URLMapping
from app.schemas import URLCreateRequest, URLCreateResponse

ALPHABET = string.ascii_letters + string.digits
SHORT_CODE_LENGTH = 12
MAX_GENERATION_ATTEMPTS = 3


def generate_short_code() -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(SHORT_CODE_LENGTH))


def create_app(
    database_url: str = DATABASE_URL,
    base_url: str = BASE_URL,
    session_factory: sessionmaker | None = None,
) -> FastAPI:
    engine = None
    if session_factory is None:
        engine = build_engine(database_url)
        session_factory = build_session_factory(engine)

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        if engine is not None:
            Base.metadata.create_all(bind=engine)
        yield
        if engine is not None:
            engine.dispose()

    application = FastAPI(title="URL Shortener", lifespan=lifespan)

    def database_session():
        yield from get_session(session_factory)

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(_, exc: RequestValidationError):
        return JSONResponse(status_code=400, content={"detail": exc.errors()})

    @application.get("/health")
    def health_check():
        return {"status": "healthy"}

    @application.post(
        "/v1/url/create",
        response_model=URLCreateResponse,
        status_code=201,
    )
    def create_short_url(
        payload: URLCreateRequest,
        session: Session = Depends(database_session),
    ):
        long_url = str(payload.long_url)

        for _ in range(MAX_GENERATION_ATTEMPTS):
            short_code = generate_short_code()
            mapping = URLMapping(short_code=short_code, long_url=long_url)
            session.add(mapping)
            try:
                session.commit()
                session.refresh(mapping)
                return URLCreateResponse(
                    short_code=mapping.short_code,
                    long_url=mapping.long_url,
                    short_url=f"{base_url}/{mapping.short_code}",
                )
            except IntegrityError:
                session.rollback()

        raise HTTPException(
            status_code=503,
            detail="Could not generate a unique short code. Please retry.",
        )

    @application.get("/{short_code}")
    def redirect_to_original(
        short_code: str,
        session: Session = Depends(database_session),
    ):
        mapping = (
            session.query(URLMapping)
            .filter(URLMapping.short_code == short_code)
            .one_or_none()
        )
        if mapping is None:
            raise HTTPException(status_code=404, detail="Short URL not found")
        return RedirectResponse(url=mapping.long_url, status_code=302)

    return application


app = create_app()
