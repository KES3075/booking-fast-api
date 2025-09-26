from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import (
    Booking, BookingCreate, BookingUpdate, SuccessResponse, 
    BookingCreateV2, BookingUpdateV2, BookingRescheduleRequest,
    BookingReassignRequest, BookingDeclineRequest
)

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_bookings(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    status: Optional[str] = Query(None, description="Filter by booking status"),
    user_id: Optional[int] = Query(None, description="Filter by user ID"),
    event_type_id: Optional[int] = Query(None, description="Filter by event type ID"),
    db: AsyncSession = Depends(get_async_db)
):
    """List bookings with optional filters"""
    try:
        filters = {}
        if status:
            filters["status"] = status
        if user_id:
            filters["userId"] = user_id
        if event_type_id:
            filters["eventTypeId"] = event_type_id
            
        response = await calcom_service.list_bookings(
            take=take,
            skip=skip,
            filters=filters if filters else None
        )
        return response
        
    except Exception as e:
        logger.error(f"Error listing bookings: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{booking_id}", response_model=Dict[str, Any])
async def get_booking(
    booking_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Get booking by ID"""
    try:
        response = await calcom_service.get_booking(booking_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching booking {booking_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_booking(
    booking_data: BookingCreateV2,
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new booking"""
    try:
        # Convert Pydantic model to dict for Cal.com API
        booking_dict = booking_data.model_dump(exclude_unset=True)
        response = await calcom_service.create_booking(booking_dict)
        return response
        
    except Exception as e:
        logger.error(f"Error creating booking: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{booking_id}", response_model=Dict[str, Any])
async def update_booking(
    booking_id: int,
    booking_data: BookingUpdateV2,
    db: AsyncSession = Depends(get_async_db)
):
    """Update booking information"""
    try:
        # Convert Pydantic model to dict for Cal.com API
        booking_dict = booking_data.model_dump(exclude_unset=True)
        response = await calcom_service.update_booking(booking_id, booking_dict)
        return response
        
    except Exception as e:
        logger.error(f"Error updating booking {booking_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{booking_id}/cancel", response_model=SuccessResponse)
async def cancel_booking(
    booking_id: int,
    reason: Optional[str] = Query(None, description="Cancellation reason"),
    db: AsyncSession = Depends(get_async_db)
):
    """Cancel a booking"""
    try:
        response = await calcom_service.cancel_booking(booking_id, reason)
        
        return SuccessResponse(
            success=True,
            message=f"Booking {booking_id} cancelled successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error cancelling booking {booking_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{booking_id}", response_model=SuccessResponse)
async def delete_booking(
    booking_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete a booking"""
    try:
        response = await calcom_service.delete_booking(booking_id)
        
        return SuccessResponse(
            success=True,
            message=f"Booking {booking_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting booking {booking_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
