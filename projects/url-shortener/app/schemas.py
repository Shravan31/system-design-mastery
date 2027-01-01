from pydantic import BaseModel, ConfigDict, HttpUrl


class URLCreateRequest(BaseModel):
    long_url: HttpUrl


class URLCreateResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    short_code: str
    long_url: str
    short_url: str
