from fastapi import APIRouter, status, HTTPException
from routers.models import links, code_len

from fastapi.responses import RedirectResponse

router = APIRouter(
    prefix="/r",
    tags=["redirect"]
)

@router.get("/{code}", status_code=status.HTTP_307_TEMPORARY_REDIRECT)
def redirect_link(code: str):
    if len(code) != code_len:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Code must be alphanumic of size 6."
        )
    else:
        for _, saved_link in enumerate(links):
            if saved_link.code == code:
                return RedirectResponse(
                    url=str(saved_link.original_url),
                    status_code=status.HTTP_307_TEMPORARY_REDIRECT
                )
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Code does not exist."
    )