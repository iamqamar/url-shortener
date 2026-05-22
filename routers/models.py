from datetime import datetime

from pydantic import AnyHttpUrl, BaseModel


class LinksIn(BaseModel):
    original_url: AnyHttpUrl


class Links(LinksIn):
    id: int
    code: str
    created_at: datetime
    clicks: int


class LinksOut(BaseModel):
    id: int
    code: str
    original_url: AnyHttpUrl
    created_at: datetime
    clicks: int
