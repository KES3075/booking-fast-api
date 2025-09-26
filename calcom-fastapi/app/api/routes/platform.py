from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
import logging

from app.db.session import get_async_db
from app.services.calcom_service import calcom_service
from app.schemas.calcom import (
    SuccessResponse, ManagedUserCreate, ManagedUserUpdate, ManagedUserResponse,
    TokenRefreshRequest, TokenRefreshResponse
)

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/docs", response_model=Dict[str, Any])
async def get_platform_documentation():
    """
    Get documentation about Cal.com Platform API v2 endpoints
    
    **Platform customers have access to managed user functionality**
    """
    return {
        "title": "Cal.com Platform API v2 Documentation",
        "description": "Platform-specific endpoints for managed users",
        "authentication": {
            "type": "OAuth Client Credentials",
            "headers": {
                "x-cal-client-id": "Your OAuth client ID",
                "x-cal-secret-key": "Your OAuth client secret"
            }
        },
        "available_operations": {
            "managed_users": "✅ Full CRUD operations on managed users",
            "token_management": "✅ Refresh and force refresh user tokens",
            "platform_webhooks": "✅ Manage platform-level webhooks"
        },
        "endpoints": {
            "POST /api/v1/platform/managed-users": "Create managed user",
            "GET /api/v1/platform/managed-users": "List managed users",
            "GET /api/v1/platform/managed-users/{id}": "Get managed user",
            "PATCH /api/v1/platform/managed-users/{id}": "Update managed user",
            "DELETE /api/v1/platform/managed-users/{id}": "Delete managed user",
            "POST /api/v1/platform/managed-users/refresh": "Refresh tokens",
            "POST /api/v1/platform/managed-users/{id}/force-refresh": "Force refresh tokens"
        },
        "use_cases": [
            "SaaS platforms managing customer scheduling",
            "Multi-tenant applications",
            "White-label scheduling solutions",
            "Enterprise customer management"
        ],
        "api_reference": "https://cal.com/docs/api-reference/v2/introduction"
    }


@router.post("/managed-users", response_model=Dict[str, Any])
async def create_managed_user(
    user_data: ManagedUserCreate,
    db: AsyncSession = Depends(get_async_db)
):
    """Create a managed user (Platform customers only)"""
    try:
        # Convert Pydantic model to dict for Cal.com API
        user_dict = user_data.model_dump(exclude_unset=True)
        response = await calcom_service.create_managed_user(user_dict)
        return response
        
    except Exception as e:
        logger.error(f"Error creating managed user: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/managed-users", response_model=Dict[str, Any])
async def list_managed_users(
    take: int = Query(250, ge=1, le=250, description="Number of items to return"),
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    db: AsyncSession = Depends(get_async_db)
):
    """List all managed users with pagination"""
    try:
        response = await calcom_service.list_managed_users(take=take, skip=skip)
        return response
        
    except Exception as e:
        logger.error(f"Error listing managed users: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/managed-users/{managed_user_id}", response_model=Dict[str, Any])
async def get_managed_user(
    managed_user_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Get managed user information"""
    try:
        response = await calcom_service.get_managed_user(managed_user_id)
        return response
        
    except Exception as e:
        logger.error(f"Error fetching managed user {managed_user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/managed-users/{managed_user_id}", response_model=Dict[str, Any])
async def update_managed_user(
    managed_user_id: str,
    user_data: ManagedUserUpdate,
    db: AsyncSession = Depends(get_async_db)
):
    """Update managed user information"""
    try:
        # Convert Pydantic model to dict for Cal.com API
        user_dict = user_data.model_dump(exclude_unset=True)
        response = await calcom_service.update_managed_user(managed_user_id, user_dict)
        return response
        
    except Exception as e:
        logger.error(f"Error updating managed user {managed_user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/managed-users/{managed_user_id}", response_model=SuccessResponse)
async def delete_managed_user(
    managed_user_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Delete a managed user"""
    try:
        response = await calcom_service.delete_managed_user(managed_user_id)
        
        return SuccessResponse(
            success=True,
            message=f"Managed user {managed_user_id} deleted successfully",
            data=response
        )
        
    except Exception as e:
        logger.error(f"Error deleting managed user {managed_user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/managed-users/refresh", response_model=Dict[str, Any])
async def refresh_managed_user_tokens(
    token_request: TokenRefreshRequest,
    db: AsyncSession = Depends(get_async_db)
):
    """Refresh managed user tokens using refresh token"""
    try:
        # Convert Pydantic model to dict for Cal.com API
        token_dict = token_request.model_dump(exclude_unset=True)
        response = await calcom_service.refresh_managed_user_tokens(token_dict)
        return response
        
    except Exception as e:
        logger.error(f"Error refreshing managed user tokens: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/managed-users/{managed_user_id}/force-refresh", response_model=Dict[str, Any])
async def force_refresh_managed_user_tokens(
    managed_user_id: str,
    db: AsyncSession = Depends(get_async_db)
):
    """Force refresh managed user tokens (when tokens are lost)"""
    try:
        response = await calcom_service.force_refresh_managed_user_tokens(managed_user_id)
        return response
        
    except Exception as e:
        logger.error(f"Error force refreshing tokens for managed user {managed_user_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
