from fastapi import APIRouter

from .endpoints.common import common_router
from .endpoints.v1.calculator import calculator_router

api_router = APIRouter()
api_router.include_router(calculator_router, tags=["Calculator"], prefix="/v1")
api_router.include_router(common_router)