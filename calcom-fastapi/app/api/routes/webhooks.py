from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import Webhook, WebhookCreate, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_webhooks(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List webhooks with pagination"""
    try:
        response = await calcom_service.list_webhooks(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing webhooks: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{webhook_id}", response_model=Dict[str, Any])
async def get_webhook(
    webhook_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get webhook by ID"""
    try:
        response = await calcom_service.get_webhook(webhook_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching webhook {webhook_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_webhook(
    webhook_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new webhook"""
    try:
        response = await calcom_service.create_webhook(webhook_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating webhook: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{webhook_id}", response_model=Dict[str, Any])
async def update_webhook(
    webhook_id: str,
    webhook_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update webhook configuration"""
    try:
        response = await calcom_service.update_webhook(webhook_id, webhook_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating webhook {webhook_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{webhook_id}", response_model=SuccessResponse)
async def delete_webhook(
    webhook_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete a webhook"""
    try:
        response = await calcom_service.delete_webhook(webhook_id)
        
        return SuccessResponse(
            success=True,
            message=f"Webhook {webhook_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting webhook {webhook_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/webhook-handler", response_model=SuccessResponse)
async def webhook_handler(
    payload: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Handle incoming webhooks from Cal.com"""
    try:
        trigger_event = payload.get("triggerEvent")
        created_at = payload.get("createdAt")
        data = payload.get("data", {})
        
        logger.info(f"Received Cal.com webhook: {trigger_event} at {created_at}")
        
        # Process different webhook events
        if trigger_event == "BOOKING_CREATED":
            logger.info("Processing new booking creation")
            # Add your booking created logic here
            
        elif trigger_event == "BOOKING_CANCELLED":
            logger.info("Processing booking cancellation")
            # Add your booking cancelled logic here
            
        elif trigger_event == "BOOKING_RESCHEDULED":
            logger.info("Processing booking reschedule")
            # Add your booking rescheduled logic here
            
        elif trigger_event == "BOOKING_PAID":
            logger.info("Processing booking payment")
            # Add your booking payment logic here
            
        elif trigger_event == "MEETING_ENDED":
            logger.info("Processing meeting end")
            # Add your meeting ended logic here
            
        # Add more event handlers as needed
        
        return SuccessResponse(
            success=True,
            message="Webhook processed successfully",
            data={"trigger_event": trigger_event, "processed_at": created_at}
        )
        
    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        raise HTTPException(status_code=500, detail=str(e))
