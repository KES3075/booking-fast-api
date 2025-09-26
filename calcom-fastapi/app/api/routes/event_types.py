from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import EventType, EventTypeCreate, EventTypeUpdate, SuccessResponse, CreateEventTypeRequest

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/docs", response_model=Dict[str, Any])
async def get_event_types_documentation():
    """
    Get documentation about Cal.com Event Types API operations
    
    **Note**: Unlike Calendly, Cal.com allows full CRUD operations on event types via API.
    """
    return {
        "title": "Cal.com Event Types API Documentation",
        "description": "Complete CRUD operations for Event Types",
        "available_operations": {
            "create": "✅ Create new event types via API",
            "read": "✅ List and get event type details",
            "update": "✅ Update event type configuration",
            "delete": "✅ Delete event types"
        },
        "endpoints": {
            "GET /api/v1/event-types/": "List event types with pagination",
            "GET /api/v1/event-types/{id}": "Get specific event type details",
            "POST /api/v1/event-types/": "Create new event type",
            "PATCH /api/v1/event-types/{id}": "Update event type",
            "DELETE /api/v1/event-types/{id}": "Delete event type"
        },
        "features": {
            "locations": "Support for multiple location types (Zoom, Google Meet, etc.)",
            "booking_fields": "Custom booking form fields",
            "confirmation": "Require confirmation before booking",
            "buffers": "Before/after event buffers",
            "minimum_notice": "Minimum booking notice period"
        },
        "api_reference": "https://docs.cal.com/docs/enterprise-features/api"
    }


@router.get("/", response_model=Dict[str, Any])
async def list_event_types(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    username: Optional[str] = Query(None, description="Filter by username"),
    db: AsyncSession = Depends(get_async_db)
):
    """List event types with pagination and optional filtering"""
    try:
        response = await calcom_service.list_event_types(
            take=take,
            skip=skip,
            username=username
        )
        return response
        
    except Exception as e:
        logger.error(f"Error listing event types: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{event_type_id}", response_model=Dict[str, Any])
async def get_event_type(
    event_type_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Get event type by ID"""
    try:
        response = await calcom_service.get_event_type(event_type_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching event type {event_type_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_event_type(
    event_type_data: CreateEventTypeRequest,
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new event type"""
    try:
        response = await calcom_service.create_event_type(event_type_data.dict())
        return response
        
    except Exception as e:
        logger.error(f"Error creating event type: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{event_type_id}", response_model=Dict[str, Any])
async def update_event_type(
    event_type_id: int,
    event_type_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update event type configuration"""
    try:
        response = await calcom_service.update_event_type(event_type_id, event_type_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating event type {event_type_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{event_type_id}", response_model=SuccessResponse)
async def delete_event_type(
    event_type_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete an event type"""
    try:
        response = await calcom_service.delete_event_type(event_type_id)
        
        return SuccessResponse(
            success=True,
            message=f"Event type {event_type_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting event type {event_type_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
