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
async def get_organization_documentation():
    """
    Get documentation about Cal.com Organization API v2 endpoints
    
    **Organization customers have enhanced team and user management**
    """
    return {
        "title": "Cal.com Organization API v2 Documentation",
        "description": "Organization-specific endpoints for enhanced management",
        "available_operations": {
            "users": "✅ Organization user management",
            "teams": "✅ Organization team management", 
            "bookings": "✅ Organization-wide booking access",
            "memberships": "✅ Team membership management",
            "schedules": "✅ User and team schedule management"
        },
        "endpoints": {
            "GET /api/v1/orgs/users": "List organization users",
            "POST /api/v1/orgs/users": "Create organization user",
            "GET /api/v1/orgs/bookings": "Get organization bookings",
            "GET /api/v1/orgs/teams": "List organization teams",
            "POST /api/v1/orgs/teams": "Create organization team",
            "GET /api/v1/orgs/memberships": "List memberships"
        },
        "api_reference": "https://cal.com/docs/api-reference/v2/introduction"
    }


# Organization Users
@router.get("/users", response_model=Dict[str, Any])
async def list_org_users(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List organization users with pagination"""
    try:
        response = await calcom_service.list_org_users(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing organization users: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/users", response_model=Dict[str, Any])
async def create_org_user(
    user_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create organization user"""
    try:
        response = await calcom_service.create_org_user(user_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating organization user: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/users/{user_id}", response_model=Dict[str, Any])
async def update_org_user(
    user_id: str,
    user_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update organization user"""
    try:
        response = await calcom_service.update_org_user(user_id, user_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating organization user {user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/users/{user_id}", response_model=SuccessResponse)
async def delete_org_user(
    user_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete organization user"""
    try:
        response = await calcom_service.delete_org_user(user_id)
        
        return SuccessResponse(
            success=True,
            message=f"Organization user {user_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting organization user {user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Organization Bookings
@router.get("/bookings", response_model=Dict[str, Any])
async def get_org_bookings(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """Get organization bookings"""
    try:
        response = await calcom_service.get_org_bookings(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching organization bookings: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/users/{user_id}/bookings", response_model=Dict[str, Any])
async def get_org_user_bookings(
    user_id: str,
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """Get bookings for a specific organization user"""
    try:
        response = await calcom_service.get_org_user_bookings(user_id, take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching bookings for user {user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Organization Teams
@router.get("/teams", response_model=Dict[str, Any])
async def list_org_teams(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List organization teams"""
    try:
        response = await calcom_service.list_org_teams(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing organization teams: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/teams", response_model=Dict[str, Any])
async def create_org_team(
    team_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create organization team"""
    try:
        response = await calcom_service.create_org_team(team_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating organization team: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/teams/{team_id}", response_model=Dict[str, Any])
async def get_org_team(
    team_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get organization team"""
    try:
        response = await calcom_service.get_org_team(team_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching organization team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/teams/{team_id}", response_model=Dict[str, Any])
async def update_org_team(
    team_id: str,
    team_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update organization team"""
    try:
        response = await calcom_service.update_org_team(team_id, team_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating organization team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/teams/{team_id}", response_model=SuccessResponse)
async def delete_org_team(
    team_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete organization team"""
    try:
        response = await calcom_service.delete_org_team(team_id)
        
        return SuccessResponse(
            success=True,
            message=f"Organization team {team_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting organization team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Organization Memberships
@router.get("/memberships", response_model=Dict[str, Any])
async def list_org_memberships(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List organization memberships"""
    try:
        response = await calcom_service.list_org_memberships(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing organization memberships: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/memberships", response_model=Dict[str, Any])
async def create_org_membership(
    membership_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create organization membership"""
    try:
        response = await calcom_service.create_org_membership(membership_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating organization membership: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/memberships/{membership_id}", response_model=Dict[str, Any])
async def get_org_membership(
    membership_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get organization membership"""
    try:
        response = await calcom_service.get_org_membership(membership_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching organization membership {membership_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/memberships/{membership_id}", response_model=Dict[str, Any])
async def update_org_membership(
    membership_id: str,
    membership_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update organization membership"""
    try:
        response = await calcom_service.update_org_membership(membership_id, membership_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating organization membership {membership_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/memberships/{membership_id}", response_model=SuccessResponse)
async def delete_org_membership(
    membership_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete organization membership"""
    try:
        response = await calcom_service.delete_org_membership(membership_id)
        
        return SuccessResponse(
            success=True,
            message=f"Organization membership {membership_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting organization membership {membership_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
