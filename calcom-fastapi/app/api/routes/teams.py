from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import Team, TeamCreate, SuccessResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", response_model=Dict[str, Any])
async def list_teams(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List teams with pagination"""
    try:
        response = await calcom_service.list_teams(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing teams: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{team_id}", response_model=Dict[str, Any])
async def get_team(
    team_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Get team by ID"""
    try:
        response = await calcom_service.get_team(team_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=Dict[str, Any])
async def create_team(
    team_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new team"""
    try:
        response = await calcom_service.create_team(team_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating team: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{team_id}", response_model=Dict[str, Any])
async def update_team(
    team_id: int,
    team_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Update team information"""
    try:
        response = await calcom_service.update_team(team_id, team_data)
        return response
        
    except Exception as e:
        logger.error(f"Error updating team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{team_id}", response_model=SuccessResponse)
async def delete_team(
    team_id: int,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete a team"""
    try:
        response = await calcom_service.delete_team(team_id)
        
        return SuccessResponse(
            success=True,
            message=f"Team {team_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# Team Memberships
@router.get("/{team_id}/memberships", response_model=Dict[str, Any])
async def list_team_memberships(
    team_id: int,
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List memberships for a specific team"""
    try:
        response = await calcom_service.list_memberships(
            take=take,
            skip=skip,
            team_id=team_id
        )
        return response
        
    except Exception as e:
        logger.error(f"Error listing memberships for team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{team_id}/memberships", response_model=Dict[str, Any])
async def create_team_membership(
    team_id: int,
    membership_data: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new team membership"""
    try:
        # Add team_id to the membership data
        membership_data["teamId"] = team_id
        response = await calcom_service.create_membership(membership_data)
        return response
        
    except Exception as e:
        logger.error(f"Error creating membership for team {team_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
