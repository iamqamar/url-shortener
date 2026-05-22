from datetime import datetime as dt

from fastapi import APIRouter, status

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", status_code=status.HTTP_200_OK)
def check_health():
    return {"version": "1.0.0", "datetime": dt.now().strftime("%H:%M:%S %d/%m/%y")}
