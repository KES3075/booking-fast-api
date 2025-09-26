from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calendly_service import calendly_service
from app.schemas.calendly import Organization, OrganizationMembership

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_organizations(
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List organizations the user belongs to"""
    try:
        response = await calendly_service.list_organizations(
            count=count,
            page_token=page_token,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing organizations: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{org_uuid}", response_model=Dict[str, Any])
async def get_organization(
    org_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get organization by UUID"""
    try:
        response = await calendly_service.get_organization(org_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching organization {org_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{org_uuid}/memberships", response_model=Dict[str, Any])
async def list_organization_memberships(
    org_uuid: str,
    count: int = Query(20, ge=1, le=100, description="Number of items to return"),
    page_token: Optional[str] = Query(None, description="Page token for pagination"),
    email: Optional[str] = Query(None, description="Filter by email"),
    sort: Optional[str] = Query(None, description="Sort order"),
    db: AsyncSession = Depends(get_async_db)
):
    """List organization memberships"""
    try:
        # Construct the full organization URI
        organization_uri = f"https://api.calendly.com/organizations/{org_uuid}"
        
        response = await calendly_service.list_organization_memberships(
            organization=organization_uri,
            count=count,
            page_token=page_token,
            email=email,
            sort=sort
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error listing memberships for organization {org_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/memberships/{membership_uuid}", response_model=Dict[str, Any])
async def get_organization_membership(
    membership_uuid: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get organization membership by UUID"""
    try:
        response = await calendly_service.get_organization_membership(membership_uuid)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching membership {membership_uuid}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
