import random
import string
from datetime import datetime as dt

from fastapi import APIRouter, HTTPException, status

from routers.models import Links, LinksIn, LinksOut

router = APIRouter(prefix="/links", tags=["Links"])

links: list[Links] = []
next_id = 101
CODE_LEN = 6


@router.get("", response_model=list[LinksOut], status_code=status.HTTP_200_OK)
def return_links():
    return links


@router.get("/{code}", response_model=LinksOut, status_code=status.HTTP_200_OK)
def search_code(code: str):
    for saved_link in links:
        if saved_link.code == code:
            return saved_link

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Code does not exist."
    )


@router.post("", response_model=LinksOut, status_code=status.HTTP_201_CREATED)
def save_link(link: LinksIn):
    global next_id

    code = gen_alphanumeric(CODE_LEN)

    new_link = Links(
        id=next_id,
        code=code,
        created_at=dt.now().replace(microsecond=0),
        clicks=0,
        **link.model_dump()
    )

    links.append(new_link)
    next_id += 1

    return new_link


@router.delete("/{code}", status_code=status.HTTP_204_NO_CONTENT)
def delete_link(code: str):
    for index, saved_link in enumerate(links):
        if saved_link.code == code:
            links.pop(index)
            return None

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Code does not exist."
    )


def gen_alphanumeric(size: int) -> str:
    code = "".join(random.choices(string.ascii_letters + string.digits, k=size))

    for _, saved_links in enumerate(links):
        if saved_links.code == code:
            code = gen_alphanumeric(CODE_LEN)

    return code
