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
    original_url: AnyHttpUrl
    code: str


links: list[Links] = []
code_len = 6
next_id = 101