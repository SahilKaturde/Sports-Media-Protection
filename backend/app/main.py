from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import get_settings

setting = get_settings()

app = FastAPI(
    title=setting.app_name,
)

app.add_middleware(
    CORSMiddleware,

    allow_origins=[setting.frontend_origin],

    allow_credentials=False,

    allow_methods=[
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE"
    ],

    allow_headers=[
        "Content-Type",
        "Authorization"
    ]
)

app.include_router(api_router)