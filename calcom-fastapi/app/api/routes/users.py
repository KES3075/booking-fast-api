from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import User, UserCreate, UserUpdate, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/me", response_model=Dict[str, Any])
async def get_current_user(db: AsyncSession = Depends(get_async_db)):
    """Get current user information from Cal.com"""
    try:
        response = await calcom_service.get_me()
        return response
        
    except Exception as e:
        logger.error(f"Error fetching current user: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=Dict[str, Any])
async def list_users(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List users with pagination"""
    try:
        response = await calcom_service.list_users(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing users: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{user_id}", response_model=Dict[str, Any])
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Get user information by ID"""
    try:
        response = await calcom_service.get_user(user_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching user {user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_user(
    user_data: Dict[str, Any],
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new user"""
    try:
        response = await calcom_service.create_user(user_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating user: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{user_id}", response_model=Dict[str, Any])
async def update_user(
    user_id: int,
    user_data: Dict[str, Any],
    db: AsyncSession = Depends(get_async_db)
):
    """Update user information"""
    try:
        response = await calcom_service.update_user(user_id, user_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating user {user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{user_id}", response_model=SuccessResponse)
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete a user"""
    try:
        response = await calcom_service.delete_user(user_id)
        
        return SuccessResponse(
            success=True,
            message=f"User {user_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting user {user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
