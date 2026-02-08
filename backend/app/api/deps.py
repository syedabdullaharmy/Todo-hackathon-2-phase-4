from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import Annotated
from ..db import get_async_session
from ..core.security import verify_jwt

security = HTTPBearer()

async def get_current_user(
    token: Annotated[HTTPAuthorizationCredentials, Depends(security)]
) -> str:
    from .middleware.auth import JWTValidator
    validator = JWTValidator()
    data = await validator.validate_token(token.credentials)
    return data.user_id

# Type alias for cleaner route dependencies
SessionDep = Annotated[AsyncSession, Depends(get_async_session)]
CurrentUserDep = Annotated[str, Depends(get_current_user)]
