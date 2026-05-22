import random
import string
from datetime import datetime as dt

from fastapi import APIRouter, HTTPException, status

from routers.models import Links, LinksIn, LinksOut, code_len, links, next_id

router = APIRouter(prefix="/links", tags=["Links"])


@router.get("", response_model=list[LinksOut], status_code=status.HTTP_200_OK)
def return_links():
    return links


@router.get("/{code}", response_model=LinksOut, status_code=status.HTTP_200_OK)
def search_code(code: str):
    if len(code) != code_len:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Code must be alphanumic of size 6.",
        )
    else:
        for _, saved_link in enumerate(links):
            if saved_link.code == code:
                return saved_link

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Code does not exist."
    )


@router.post("", response_model=LinksOut, status_code=status.HTTP_201_CREATED)
def save_link(link: LinksIn):
    code = gen_alphanumeric(code_len)

    new_link = Links(
        id=next_id,
        code=code,
        created_at=dt.strptime(
            dt.now().strftime("%H:%M:%S %d/%m/%y"), "%H:%M:%S %d/%m/%y"
        ),
        clicks=0,
        **link.model_dump()
    )

    links.append(new_link)

    return new_link


@router.delete("/{code}", status_code=status.HTTP_204_NO_CONTENT)
def delete_link(code: str):
    if len(code) != code_len:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Code must be alphanumic of size 6.",
        )
    else:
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
            code = gen_alphanumeric(code_len)

    return code
