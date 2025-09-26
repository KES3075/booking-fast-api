from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import Schedule, ScheduleCreate, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_schedules(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    user_id: Optional[int] = Query(None, description="Filter by user ID"),
    db: AsyncSession = Depends(get_async_db)
):
    """List schedules with optional user filter"""
    try:
        response = await calcom_service.list_schedules(
            take=take,
            skip=skip,
            user_id=user_id
        )
        return response
        
    except Exception as e:
        logger.error(f"Error listing schedules: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{schedule_id}", response_model=Dict[str, Any])
async def get_schedule(
    schedule_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Get schedule by ID"""
    try:
        response = await calcom_service.get_schedule(schedule_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching schedule {schedule_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_schedule(
    schedule_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new schedule"""
    try:
        response = await calcom_service.create_schedule(schedule_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating schedule: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{schedule_id}", response_model=Dict[str, Any])
async def update_schedule(
    schedule_id: int,
    schedule_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update schedule configuration"""
    try:
        response = await calcom_service.update_schedule(schedule_id, schedule_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating schedule {schedule_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{schedule_id}", response_model=SuccessResponse)
async def delete_schedule(
    schedule_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete a schedule"""
    try:
        response = await calcom_service.delete_schedule(schedule_id)
        
        return SuccessResponse(
            success=True,
            message=f"Schedule {schedule_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting schedule {schedule_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
