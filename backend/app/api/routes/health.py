from fastapi import APIRouter

from app.core.config import get_settings

setting = get_settings()

router = APIRouter(
    prefix="/health",
    tags = ["Health"]
)

@router.get("")
def get_health():
    return {
        "SERVICE NAME":setting.app_name,
        "STATUS":"ok"
    }