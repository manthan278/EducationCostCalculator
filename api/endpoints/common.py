from fastapi import APIRouter
from fastapi.responses import HTMLResponse

common_router = APIRouter()


@common_router.get("/", include_in_schema=False)
async def read_root():
    return HTMLResponse(
        "<h2>Canadian Calculator APIs are up and running!</h2>",
        status_code=200
    )
