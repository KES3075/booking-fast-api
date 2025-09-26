from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any, List
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import WebhookSubscription, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/", response_model=Dict[str, Any])
async def create_webhook_subscription(
    webhook_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create a webhook subscription"""
    try:
        url = webhook_data.get("url")
        events = webhook_data.get("events", [])
        organization = webhook_data.get("organization")
        user = webhook_data.get("user")
        scope = webhook_data.get("scope", "user")
        
        if not url or not events:
            raise HTTPException(status_code=400, detail="URL and events are required")
        
        response = await calendly_service.create_webhook_subscription(
            url=url,
            events=events,
            organization=organization,
            user=user,
            scope=scope
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error creating webhook subscription: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=Dict[str, Any])
async def list_webhook_subscriptions(
    organization: Optional[str] = Query(None, description="Organization URI to filter by"),
    user: Optional[str] = Query(None, description="User URI to filter by"),
    scope: Optional[str] = Query(None, description="Scope to filter by"),
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List webhook subscriptions"""
    try:
        response = await calendly_service.list_webhook_subscriptions(
            organization=organization,
            user=user,
            scope=scope,
            count=count,
            page_token=page_token,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing webhook subscriptions: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{webhook_uuid}", response_model=Dict[str, Any])
async def get_webhook_subscription(
    webhook_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get webhook subscription by UUID"""
    try:
        response = await calendly_service.get_webhook_subscription(webhook_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching webhook subscription {webhook_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{webhook_uuid}", response_model=SuccessResponse)
async def delete_webhook_subscription(
    webhook_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete webhook subscription"""
    try:
        response = await calendly_service.delete_webhook_subscription(webhook_uuid)
        
        return SuccessResponse(
            success=True,
            message=f"Webhook subscription {webhook_uuid} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting webhook subscription {webhook_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/webhook-handler", response_model=SuccessResponse)
async def webhook_handler(
    payload: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Handle incoming webhooks from Calendly"""
    try:
        event = payload.get("event")
        created_at = payload.get("created_at")
        payload_data = payload.get("payload", {})
        
        logger.info(f"Received webhook event: {event} at {created_at}")
        
        # Here you can add logic to process different webhook events
        # For example, store the event data in your database
        
        if event == "invitee.created":
            # Handle new invitee creation
            logger.info("Processing new invitee creation")
        elif event == "invitee.canceled":
            # Handle invitee cancellation
            logger.info("Processing invitee cancellation")
        # Add more event handlers as needed
        
        return SuccessResponse(
            success=True,
            message="Webhook processed successfully",
            data={"event": event, "processed_at": created_at}
        )
        
    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        raise HTTPException(status_code=500, detail=str(e))
