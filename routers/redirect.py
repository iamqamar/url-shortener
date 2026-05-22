from fastapi import APIRouter, HTTPException, status
from fastapi.responses import RedirectResponse

from routers.links import links

router = APIRouter(prefix="/r", tags=["redirect"])


@router.get("/{code}", status_code=status.HTTP_307_TEMPORARY_REDIRECT)
def redirect_link(code: str):
    for saved_link in links:
        if saved_link.code == code:
            saved_link.clicks += 1
            return RedirectResponse(
                url=str(saved_link.original_url),
                status_code=status.HTTP_307_TEMPORARY_REDIRECT,
            )

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Code does not exist."
    )
