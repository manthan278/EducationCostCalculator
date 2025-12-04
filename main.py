from starlette.responses import JSONResponse

from core import app_settings
from core import TAGS_METADATA
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from api import api_router

# Main application object
app = FastAPI(
    title = app_settings.openapi_docs_title,
    description=app_settings.openapi_docs_description,
    openapi_tags=TAGS_METADATA,
)


app.include_router(api_router, prefix="/api")
# Middleware for handling CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=app_settings.cors_origins,
    allow_credentials=True,
    allow_methods=app_settings.allow_methods,
    allow_headers=app_settings.allow_headers,
    expose_headers=app_settings.expose_headers,
)
@app.middleware('http')
async def validate_ip(request: Request, call_next):
    # Get client IP
    ip = str(request.client.host)
    print(f"Received IP Address: {ip}")
    # Check if IP is allowed
    # if ip not in app_settings.whitelisted_ips:
    #     data = {
    #         'message': f'IP {ip} is not allowed to access this resource.'
    #     }
    #     return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content=data)

    # Proceed if IP is allowed
    return await call_next(request)