from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import User, UserCreate, UserUpdate, SuccessResponse, ApiError

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/me", response_model=User)
async def get_current_user(db: AsyncSession = Depends(get_async_db)):
    """Get current user information from Calendly"""
    try:
        response = await calendly_service.get_current_user()
        user_data = response.get("resource", {})
        
        # Transform Calendly response to our schema
        user = User(
            id=user_data.get("uri", "").split("/")[-1],
            calendly_user_uri=user_data.get("uri", ""),
            name=user_data.get("name", ""),
            email=user_data.get("email", ""),
            scheduling_url=user_data.get("scheduling_url"),
            timezone=user_data.get("timezone"),
            avatar_url=user_data.get("avatar_url"),
            created_at=user_data.get("created_at"),
            updated_at=user_data.get("updated_at")
        )
        
        return user
        
    except Exception as e:
        logger.error(f"Error fetching current user: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{user_uri}", response_model=User)
async def get_user(
    user_uri: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get user information by URI"""
    try:
        response = await calendly_service.get_user(user_uri)
        user_data = response.get("resource", {})
        
        user = User(
            id=user_data.get("uri", "").split("/")[-1],
            calendly_user_uri=user_data.get("uri", ""),
            name=user_data.get("name", ""),
            email=user_data.get("email", ""),
            scheduling_url=user_data.get("scheduling_url"),
            timezone=user_data.get("timezone"),
            avatar_url=user_data.get("avatar_url"),
            created_at=user_data.get("created_at"),
            updated_at=user_data.get("updated_at")
        )
        
        return user
        
    except Exception as e:
        logger.error(f"Error fetching user {user_uri}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
