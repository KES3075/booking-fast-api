from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import ScheduledEvent, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_scheduled_events(
    user: Optional[str] = Query(None, description="User URI to filter by"),
    organization: Optional[str] = Query(None, description="Organization URI to filter by"),
    invitee_email: Optional[str] = Query(None, description="Invitee email to filter by"),
    status: Optional[str] = Query(None, description="Event status to filter by"),
    min_start_time: Optional[str] = Query(None, description="Minimum start time in ISO 8601 format"),
    max_start_time: Optional[str] = Query(None, description="Maximum start time in ISO 8601 format"),
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List scheduled events"""
    try:
        response = await calendly_service.list_scheduled_events(
            user=user,
            organization=organization,
            invitee_email=invitee_email,
            status=status,
            min_start_time=min_start_time,
            max_start_time=max_start_time,
            count=count,
            page_token=page_token,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing scheduled events: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{event_uuid}", response_model=Dict[str, Any])
async def get_scheduled_event(
    event_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get scheduled event by UUID"""
    try:
        response = await calendly_service.get_scheduled_event(event_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching scheduled event {event_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{event_uuid}", response_model=SuccessResponse)
async def cancel_scheduled_event(
    event_uuid: str,
    reason: Optional[str] = Query(None, description="Cancellation reason"),
    db: AsyncSession = Depends(get_async_db)
):
    """Cancel a scheduled event"""
    try:
        response = await calendly_service.cancel_scheduled_event(event_uuid, reason)
        
        return SuccessResponse(
            success=True,
            message=f"Event {event_uuid} has been cancelled successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error cancelling event {event_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{event_uuid}/invitees", response_model=Dict[str, Any])
async def list_event_invitees(
    event_uuid: str,
    count: int = Query(100, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    email: Optional[str] = Query(None, description="Filter by email"),
    status: Optional[str] = Query(None, description="Filter by status"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List invitees for a specific event"""
    try:
        response = await calendly_service.list_event_invitees(
            event_uuid=event_uuid,
            count=count,
            page_token=page_token,
            email=email,
            status=status,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing invitees for event {event_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
