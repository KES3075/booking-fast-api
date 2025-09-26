from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import Invitee, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/{invitee_uuid}", response_model=Dict[str, Any])
async def get_invitee(
    invitee_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get invitee by UUID"""
    try:
        response = await calendly_service.get_invitee(invitee_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching invitee {invitee_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{invitee_uuid}/no_show", response_model=SuccessResponse)
async def create_invitee_no_show(
    invitee_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Mark an invitee as no-show"""
    try:
        # Construct the full invitee URI
        invitee_uri = f"https://api.calendly.com/scheduled_events/invitees/{invitee_uuid}"
        
        response = await calendly_service.create_invitee_no_show(invitee_uri)
        
        return SuccessResponse(
            success=True,
            message=f"Invitee {invitee_uuid} marked as no-show successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error marking invitee {invitee_uuid} as no-show: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{invitee_uuid}/no_show", response_model=SuccessResponse)
async def delete_invitee_no_show(
    invitee_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Remove no-show mark from an invitee"""
    try:
        response = await calendly_service.delete_invitee_no_show(invitee_uuid)
        
        return SuccessResponse(
            success=True,
            message=f"No-show mark removed from invitee {invitee_uuid} successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error removing no-show mark from invitee {invitee_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
