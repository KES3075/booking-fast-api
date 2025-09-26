from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import EventType, SuccessResponse, CalendlyApiResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_event_types(
    user: Optional[str] = Query(None, description="User URI to filter by"),
    organization: Optional[str] = Query(None, description="Organization URI to filter by"),
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    sort: Optional[str] = Query(None, description="Sort order"),
    active: Optional[bool] = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_async_db)
):
    """List event types"""
    try:
        response = await calendly_service.list_event_types(
            user=user,
            organization=organization,
            count=count,
            page_token=page_token,
            sort=sort,
            active=active
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing event types: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{event_type_uuid}", response_model=Dict[str, Any])
async def get_event_type(
    event_type_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get event type by UUID"""
    try:
        response = await calendly_service.get_event_type(event_type_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching event type {event_type_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{event_type_uuid}/available_times", response_model=Dict[str, Any])
async def list_available_times(
    event_type_uuid: str,
    start_time: str = Query(..., description="Start time in ISO 8601 format"),
    end_time: str = Query(..., description="End time in ISO 8601 format"),
    db: AsyncSession = Depends(get_async_db)
):
    """List available times for an event type"""
    try:
        # Construct the full event type URI
        event_type_uri = f"https://api.calendly.com/event_types/{event_type_uuid}"
        
        response = await calendly_service.list_available_times(
            event_type=event_type_uri,
            start_time=start_time,
            end_time=end_time
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error fetching available times for {event_type_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
