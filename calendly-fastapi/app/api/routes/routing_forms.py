from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import RoutingForm

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_routing_forms(
    organization: str = Query(..., description="Organization URI to filter by"),
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List routing forms"""
    try:
        response = await calendly_service.list_routing_forms(
            organization=organization,
            count=count,
            page_token=page_token,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing routing forms: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{form_uuid}", response_model=Dict[str, Any])
async def get_routing_form(
    form_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get routing form by UUID"""
    try:
        response = await calendly_service.get_routing_form(form_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching routing form {form_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{form_uuid}/submissions", response_model=Dict[str, Any])
async def list_routing_form_submissions(
    form_uuid: str,
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List routing form submissions"""
    try:
        response = await calendly_service.list_routing_form_submissions(
            form_uuid=form_uuid,
            count=count,
            page_token=page_token,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing submissions for routing form {form_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/submissions/{submission_uuid}", response_model=Dict[str, Any])
async def get_routing_form_submission(
    submission_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get routing form submission by UUID"""
    try:
        response = await calendly_service.get_routing_form_submission(submission_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching routing form submission {submission_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
