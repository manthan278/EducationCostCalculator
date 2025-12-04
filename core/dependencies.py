# Dependency to get DB session
from fastapi import HTTPException, Request, status
from fastapi.security import HTTPBearer

from core import app_settings
from db.session import SessionLocal


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class VerifyUserToken(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(VerifyUserToken, self).__init__(auto_error=auto_error)

    def get_authorization_scheme_param(self, authorization: str):
        """
        Parse the Authorization header.

        :param authorization: The value of the Authorization header.
        :return: A tuple of (scheme, param), where scheme is the authorization scheme
                 (e.g., "Bearer") and param is the rest of the header (e.g., the token).
        """
        if authorization:
            split = authorization.split(" ")
            if len(split) != 2:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid authorization header",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            return split[0], split[1]
        else:
            raise HTTPException(
                status_code=400,
                detail="Please include bearer token in Authorization header",
            )


    async def __call__(self, request: Request):
        authorization: str = request.headers.get("Authorization")
        scheme, param = self.get_authorization_scheme_param(authorization)
        if not authorization or scheme.lower() != "bearer":
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Not authenticated",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            else:
                return None

        if app_settings.API_KEY != param:
            raise HTTPException(status_code=401, detail="Invalid authorization token. Please send the correct token.")