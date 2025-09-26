from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/docs", response_model=Dict[str, Any])
async def get_slots_documentation():
    """
    Get documentation about Cal.com Slots API v2 endpoints
    
    **Slot management for real-time availability and reservations**
    """
    return {
        "title": "Cal.com Slots API v2 Documentation",
        "description": "Advanced slot management and reservation system",
        "available_operations": {
            "availability": "✅ Get available time slots for event types",
            "reservations": "✅ Reserve, update, and release slots",
            "real_time": "✅ Real-time slot availability checking"
        },
        "endpoints": {
            "GET /api/v1/slots": "Get available time slots",
            "POST /api/v1/slots": "Reserve a time slot",
            "GET /api/v1/slots/{id}": "Get reserved slot details",
            "PATCH /api/v1/slots/{id}": "Update reserved slot",
            "DELETE /api/v1/slots/{id}": "Release reserved slot"
        },
        "use_cases": [
            "Real-time slot availability",
            "Temporary slot reservations",
            "Custom booking flows",
            "Multi-step booking processes"
        ],
        "api_reference": "https://cal.com/docs/api-reference/v2/introduction"
    }


@router.get("/", response_model=Dict[str, Any])
async def get_available_slots(
    event_type_id: str = Query(..., description="Event type ID to check availability"),
    start_time: str = Query(..., description="Start time for availability window (ISO 8601)"),
    end_time: str = Query(..., description="End time for availability window (ISO 8601)"),
    timezone: Optional[str] = Query(None, description="Timezone for the slots"),
    db: AsyncSession = Depends(get_async_db)
):
    """Get available time slots for an event type"""
    try:
        response = await calcom_service.get_available_slots(
            event_type_id=event_type_id,
            start_time=start_time,
            end_time=end_time,
            timezone=timezone
        )
        return response
        
    except Exception as e:
        logger.error(f"Error fetching available slots: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def reserve_slot(
    slot_data: Dict[str, Any] = Body(..., example={
        "eventTypeId": "123",
        "slotTime": "2024-12-01T10:00:00Z",
        "duration": 30,
        "timeZone": "America/New_York"
    }),
    db: AsyncSession = Depends(get_async_db)
):
    """Reserve a time slot"""
    try:
        response = await calcom_service.reserve_slot(slot_data)
        return response
        
    except Exception as e:
        logger.error(f"Error reserving slot: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{slot_id}", response_model=Dict[str, Any])
async def get_reserved_slot(
    slot_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get reserved slot details"""
    try:
        response = await calcom_service.get_reserved_slot(slot_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching reserved slot {slot_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{slot_id}", response_model=Dict[str, Any])
async def update_reserved_slot(
    slot_id: str,
    slot_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update reserved slot"""
    try:
        response = await calcom_service.update_reserved_slot(slot_id, slot_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating reserved slot {slot_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{slot_id}", response_model=SuccessResponse)
async def delete_reserved_slot(
    slot_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete/release reserved slot"""
    try:
        response = await calcom_service.delete_reserved_slot(slot_id)
        
        return SuccessResponse(
            success=True,
            message=f"Reserved slot {slot_id} released successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error releasing reserved slot {slot_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
