from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import Availability, AvailabilityCreate, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_availabilities(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    user_id: Optional[int] = Query(None, description="Filter by user ID"),
    db: AsyncSession = Depends(get_async_db)
):
    """List availabilities with optional user filter"""
    try:
        response = await calcom_service.list_availabilities(
            take=take,
            skip=skip,
            user_id=user_id
        )
        return response
        
    except Exception as e:
        logger.error(f"Error listing availabilities: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{availability_id}", response_model=Dict[str, Any])
async def get_availability(
    availability_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Get availability by ID"""
    try:
        response = await calcom_service.get_availability(availability_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching availability {availability_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_availability(
    availability_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new availability"""
    try:
        response = await calcom_service.create_availability(availability_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating availability: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{availability_id}", response_model=Dict[str, Any])
async def update_availability(
    availability_id: int,
    availability_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update availability configuration"""
    try:
        response = await calcom_service.update_availability(availability_id, availability_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating availability {availability_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{availability_id}", response_model=SuccessResponse)
async def delete_availability(
    availability_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete an availability"""
    try:
        response = await calcom_service.delete_availability(availability_id)
        
        return SuccessResponse(
            success=True,
            message=f"Availability {availability_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting availability {availability_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/slots/busy", response_model=Dict[str, Any])
async def get_busy_times(
    username: str = Query(..., description="Username to check busy times for"),
    date_from: str = Query(..., description="Start date (ISO format)"),
    date_to: str = Query(..., description="End date (ISO format)"),
    event_type_id: Optional[int] = Query(None, description="Specific event type ID"),
    db: AsyncSession = Depends(get_async_db)
):
    """Get busy times for a user within a date range"""
    try:
        response = await calcom_service.get_busy_times(
            username=username,
            date_from=date_from,
            date_to=date_to,
            event_type_id=event_type_id
        )
        return response
        
    except Exception as e:
        logger.error(f"Error getting busy times: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/slots/available", response_model=Dict[str, Any])
async def get_available_slots(
    username: str = Query(..., description="Username to check availability for"),
    date_from: str = Query(..., description="Start date (ISO format)"),
    date_to: str = Query(..., description="End date (ISO format)"),
    event_type_id: int = Query(..., description="Event type ID"),
    db: AsyncSession = Depends(get_async_db)
):
    """Get available booking slots for a user and event type"""
    try:
        response = await calcom_service.get_available_slots(
            username=username,
            date_from=date_from,
            date_to=date_to,
            event_type_id=event_type_id
        )
        return response
        
    except Exception as e:
        logger.error(f"Error getting available slots: {e}")
        raise HTTPException(status_code=500, detail=str(e))
