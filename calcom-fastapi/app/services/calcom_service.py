import httpx
import logging
from typing import Optional, Dict, Any, List, Union
from pydantic import BaseModel
from app.core.config import settings
from app.schemas.calcom import (
    CalcomApiResponse, UserCreate, UserUpdate, ManagedUserCreate, ManagedUserUpdate, ManagedUserResponse,
    TokenRefreshRequest, TokenRefreshResponse, OrganizationUserCreate, OrganizationUserUpdate,
    OrganizationTeamCreate, OrganizationTeamUpdate, OrganizationMembershipCreate,
    OrganizationMembershipUpdate, EventTypeCreateV2, EventTypeUpdateV2, BookingCreateV2,
    BookingUpdateV2, BookingRescheduleRequest, BookingReassignRequest, BookingDeclineRequest,
    ScheduleCreateV2, ScheduleUpdateV2, SlotAvailabilityRequest, SlotReservationRequest,
    SlotReservationUpdate, WebhookCreateV2, WebhookUpdateV2, TeamCreateV2, TeamUpdateV2,
    TeamMembershipCreateV2, TeamMembershipUpdateV2, ConferencingAppConnect,
    ConferencingAppDefault, CalendarConnect, CalendarBusyTimeRequest
)

logger = logging.getLogger(__name__)


class CalcomService:
    def __init__(self):
        self.base_url = settings.calcom_api_base_url
        self.timeout = httpx.Timeout(30.0)
        
    def _get_headers(self, auth_type: str = "api_key", access_token: Optional[str] = None) -> Dict[str, str]:
        """Get headers based on authentication type"""
        headers = {"Content-Type": "application/json"}
        
        if auth_type == "api_key":
            headers["Authorization"] = f"Bearer {settings.calcom_api_key}"
        elif auth_type == "oauth_client":
            headers["x-cal-client-id"] = settings.calcom_client_id
            headers["x-cal-secret-key"] = settings.calcom_client_secret
        elif auth_type == "managed_user" and access_token:
            headers["Authorization"] = f"Bearer {access_token}"
            
        return headers

    async def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Union[Dict[str, Any], BaseModel]] = None,
        auth_type: str = "api_key",
        access_token: Optional[str] = None
    ) -> Dict[str, Any]:
        """Make an HTTP request to Cal.com API v2"""
        url = f"{self.base_url}{endpoint}"
        headers = self._get_headers(auth_type, access_token)
        
        # Convert Pydantic model to dict if needed
        if isinstance(json_data, BaseModel):
            json_data = json_data.model_dump(exclude_unset=True)
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.request(
                    method=method,
                    url=url,
                    headers=headers,
                    params=params,
                    json=json_data
                )
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error {e.response.status_code}: {e.response.text}")
                raise
            except httpx.RequestError as e:
                logger.error(f"Request error: {e}")
                raise
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                raise

    # ===== PLATFORM ENDPOINTS (require OAuth client credentials) =====
    
    async def create_managed_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a managed user (Platform customers only)"""
        return await self._make_request("POST", "/platform/managed-users", json_data=user_data, auth_type="oauth_client")
    
    async def get_managed_user(self, managed_user_id: str) -> Dict[str, Any]:
        """Get managed user information"""
        return await self._make_request("GET", f"/platform/managed-users/{managed_user_id}", auth_type="oauth_client")
    
    async def list_managed_users(self, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """List all managed users"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/platform/managed-users", params=params, auth_type="oauth_client")
    
    async def update_managed_user(self, managed_user_id: str, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update managed user"""
        return await self._make_request("PATCH", f"/platform/managed-users/{managed_user_id}", json_data=user_data, auth_type="oauth_client")
    
    async def delete_managed_user(self, managed_user_id: str) -> Dict[str, Any]:
        """Delete managed user"""
        return await self._make_request("DELETE", f"/platform/managed-users/{managed_user_id}", auth_type="oauth_client")
    
    async def refresh_managed_user_tokens(self, refresh_request: Dict[str, Any]) -> Dict[str, Any]:
        """Refresh managed user tokens"""
        return await self._make_request("POST", "/platform/managed-users/refresh", 
                                      json_data=refresh_request, auth_type="oauth_client")
    
    async def force_refresh_managed_user_tokens(self, managed_user_id: str) -> Dict[str, Any]:
        """Force refresh managed user tokens"""
        return await self._make_request("POST", f"/platform/managed-users/{managed_user_id}/force-refresh", auth_type="oauth_client")

    # ===== ME ENDPOINTS =====
    
    async def get_me(self) -> Dict[str, Any]:
        """Get current user information"""
        return await self._make_request("GET", "/me")
    
    async def update_me(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update my profile"""
        return await self._make_request("PATCH", "/me", json_data=user_data)

    # ===== USER ENDPOINTS (LEGACY/COMPATIBILITY) =====
    
    async def get_user(self, user_id: int) -> Dict[str, Any]:
        """Get user information by ID (legacy endpoint)"""
        return await self._make_request("GET", f"/users/{user_id}")

    async def list_users(self, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """List users with pagination (legacy endpoint)"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/users", params=params)

    async def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new user (legacy endpoint)"""
        return await self._make_request("POST", "/users", json_data=user_data)

    async def update_user(self, user_id: int, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update user information (legacy endpoint)"""
        return await self._make_request("PATCH", f"/users/{user_id}", json_data=user_data)

    async def delete_user(self, user_id: int) -> Dict[str, Any]:
        """Delete a user (legacy endpoint)"""
        return await self._make_request("DELETE", f"/users/{user_id}")

    # ===== ORGANIZATION ENDPOINTS =====
    
    async def list_org_users(self, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """List organization users"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/orgs/users", params=params)
    
    async def create_org_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create organization user"""
        return await self._make_request("POST", "/orgs/users", json_data=user_data)
    
    async def update_org_user(self, user_id: str, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update organization user"""
        return await self._make_request("PATCH", f"/orgs/users/{user_id}", json_data=user_data)
    
    async def delete_org_user(self, user_id: str) -> Dict[str, Any]:
        """Delete organization user"""
        return await self._make_request("DELETE", f"/orgs/users/{user_id}")
    
    async def get_org_bookings(self, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """Get organization bookings"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/orgs/bookings", params=params)
    
    async def get_org_user_bookings(self, user_id: str, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """Get bookings for a specific organization user"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", f"/orgs/users/{user_id}/bookings", params=params)
    
    # Organization Teams
    async def list_org_teams(self, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """List organization teams"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/orgs/teams", params=params)
    
    async def create_org_team(self, team_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create organization team"""
        return await self._make_request("POST", "/orgs/teams", json_data=team_data)
    
    async def get_org_team(self, team_id: str) -> Dict[str, Any]:
        """Get organization team"""
        return await self._make_request("GET", f"/orgs/teams/{team_id}")
    
    async def update_org_team(self, team_id: str, team_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update organization team"""
        return await self._make_request("PATCH", f"/orgs/teams/{team_id}", json_data=team_data)
    
    async def delete_org_team(self, team_id: str) -> Dict[str, Any]:
        """Delete organization team"""
        return await self._make_request("DELETE", f"/orgs/teams/{team_id}")
    
    # Organization Team Memberships
    async def list_org_memberships(self, take: int = 250, skip: int = 0) -> Dict[str, Any]:
        """List organization memberships"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/orgs/memberships", params=params)
    
    async def create_org_membership(self, membership_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create organization membership"""
        return await self._make_request("POST", "/orgs/memberships", json_data=membership_data)
    
    async def get_org_membership(self, membership_id: str) -> Dict[str, Any]:
        """Get organization membership"""
        return await self._make_request("GET", f"/orgs/memberships/{membership_id}")
    
    async def update_org_membership(self, membership_id: str, membership_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update organization membership"""
        return await self._make_request("PATCH", f"/orgs/memberships/{membership_id}", json_data=membership_data)
    
    async def delete_org_membership(self, membership_id: str) -> Dict[str, Any]:
        """Delete organization membership"""
        return await self._make_request("DELETE", f"/orgs/memberships/{membership_id}")

    # Event Types endpoints
    async def list_event_types(
        self,
        take: int = 250,
        skip: int = 0,
        username: Optional[str] = None
    ) -> Dict[str, Any]:
        """List event types"""
        params = {"take": take, "skip": skip}
        if username:
            params["username"] = username
        return await self._make_request("GET", "/event-types", params=params)

    async def get_event_type(self, event_type_id: int) -> Dict[str, Any]:
        """Get event type by ID"""
        return await self._make_request("GET", f"/event-types/{event_type_id}")

    async def create_event_type(self, event_type_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new event type"""
        return await self._make_request("POST", "/event-types", json_data=event_type_data)

    async def update_event_type(self, event_type_id: int, event_type_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update event type"""
        return await self._make_request("PATCH", f"/event-types/{event_type_id}", json_data=event_type_data)

    async def delete_event_type(self, event_type_id: int) -> Dict[str, Any]:
        """Delete an event type"""
        return await self._make_request("DELETE", f"/event-types/{event_type_id}")

    # Bookings endpoints
    async def list_bookings(
        self,
        take: int = 250,
        skip: int = 0,
        filters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """List bookings with optional filters"""
        params = {"take": take, "skip": skip}
        if filters:
            params.update(filters)
        return await self._make_request("GET", "/bookings", params=params)

    async def get_booking(self, booking_id: int) -> Dict[str, Any]:
        """Get booking by ID"""
        return await self._make_request("GET", f"/bookings/{booking_id}")

    async def create_booking(self, booking_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new booking"""
        return await self._make_request("POST", "/bookings", json_data=booking_data)

    async def update_booking(self, booking_id: int, booking_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update booking"""
        return await self._make_request("PATCH", f"/bookings/{booking_id}", json_data=booking_data)

    async def cancel_booking(self, booking_id: int, reason: Optional[str] = None) -> Dict[str, Any]:
        """Cancel a booking"""
        data = {"status": "CANCELLED"}
        if reason:
            data["cancellation_reason"] = reason
        return await self._make_request("PATCH", f"/bookings/{booking_id}", json_data=data)

    async def delete_booking(self, booking_id: int) -> Dict[str, Any]:
        """Delete a booking"""
        return await self._make_request("DELETE", f"/bookings/{booking_id}")
    
    async def reschedule_booking(self, booking_id: int, reschedule_data: Dict[str, Any]) -> Dict[str, Any]:
        """Reschedule a booking"""
        return await self._make_request("PATCH", f"/bookings/{booking_id}/reschedule", json_data=reschedule_data)
    
    async def reassign_booking(self, booking_id: int, reassign_data: Dict[str, Any]) -> Dict[str, Any]:
        """Reassign a booking to another user"""
        return await self._make_request("PATCH", f"/bookings/{booking_id}/reassign", json_data=reassign_data)
    
    async def decline_booking(self, booking_id: int, decline_data: Dict[str, Any]) -> Dict[str, Any]:
        """Decline a booking"""
        return await self._make_request("PATCH", f"/bookings/{booking_id}/decline", json_data=decline_data)

    # Schedules endpoints
    async def list_schedules(
        self,
        take: int = 250,
        skip: int = 0,
        user_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """List schedules"""
        params = {"take": take, "skip": skip}
        if user_id:
            params["userId"] = user_id
        return await self._make_request("GET", "/schedules", params=params)

    async def get_schedule(self, schedule_id: int) -> Dict[str, Any]:
        """Get schedule by ID"""
        return await self._make_request("GET", f"/schedules/{schedule_id}")

    async def create_schedule(self, schedule_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new schedule"""
        return await self._make_request("POST", "/schedules", json_data=schedule_data)

    async def update_schedule(self, schedule_id: int, schedule_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update schedule"""
        return await self._make_request("PATCH", f"/schedules/{schedule_id}", json_data=schedule_data)

    async def delete_schedule(self, schedule_id: int) -> Dict[str, Any]:
        """Delete a schedule"""
        return await self._make_request("DELETE", f"/schedules/{schedule_id}")

    # Availabilities endpoints
    async def list_availabilities(
        self,
        take: int = 250,
        skip: int = 0,
        user_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """List availabilities"""
        params = {"take": take, "skip": skip}
        if user_id:
            params["userId"] = user_id
        return await self._make_request("GET", "/availabilities", params=params)

    async def get_availability(self, availability_id: int) -> Dict[str, Any]:
        """Get availability by ID"""
        return await self._make_request("GET", f"/availabilities/{availability_id}")

    async def create_availability(self, availability_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new availability"""
        return await self._make_request("POST", "/availabilities", json_data=availability_data)

    async def update_availability(self, availability_id: int, availability_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update availability"""
        return await self._make_request("PATCH", f"/availabilities/{availability_id}", json_data=availability_data)

    async def delete_availability(self, availability_id: int) -> Dict[str, Any]:
        """Delete an availability"""
        return await self._make_request("DELETE", f"/availabilities/{availability_id}")

    # Teams endpoints
    async def list_teams(
        self,
        take: int = 250,
        skip: int = 0
    ) -> Dict[str, Any]:
        """List teams"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/teams", params=params)

    async def get_team(self, team_id: int) -> Dict[str, Any]:
        """Get team by ID"""
        return await self._make_request("GET", f"/teams/{team_id}")

    async def create_team(self, team_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new team"""
        return await self._make_request("POST", "/teams", json_data=team_data)

    async def update_team(self, team_id: int, team_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update team"""
        return await self._make_request("PATCH", f"/teams/{team_id}", json_data=team_data)

    async def delete_team(self, team_id: int) -> Dict[str, Any]:
        """Delete a team"""
        return await self._make_request("DELETE", f"/teams/{team_id}")

    # Memberships endpoints
    async def list_memberships(
        self,
        take: int = 250,
        skip: int = 0,
        team_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """List memberships"""
        params = {"take": take, "skip": skip}
        if team_id:
            params["teamId"] = team_id
        return await self._make_request("GET", "/memberships", params=params)

    async def get_membership(self, membership_id: int) -> Dict[str, Any]:
        """Get membership by ID"""
        return await self._make_request("GET", f"/memberships/{membership_id}")

    async def create_membership(self, membership_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new membership"""
        return await self._make_request("POST", "/memberships", json_data=membership_data)

    async def update_membership(self, membership_id: int, membership_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update membership"""
        return await self._make_request("PATCH", f"/memberships/{membership_id}", json_data=membership_data)

    async def delete_membership(self, membership_id: int) -> Dict[str, Any]:
        """Delete a membership"""
        return await self._make_request("DELETE", f"/memberships/{membership_id}")

    # Webhooks endpoints
    async def list_webhooks(
        self,
        take: int = 250,
        skip: int = 0
    ) -> Dict[str, Any]:
        """List webhooks"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/webhooks", params=params)

    async def get_webhook(self, webhook_id: str) -> Dict[str, Any]:
        """Get webhook by ID"""
        return await self._make_request("GET", f"/webhooks/{webhook_id}")

    async def create_webhook(self, webhook_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new webhook"""
        return await self._make_request("POST", "/webhooks", json_data=webhook_data)

    async def update_webhook(self, webhook_id: str, webhook_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update webhook"""
        return await self._make_request("PATCH", f"/webhooks/{webhook_id}", json_data=webhook_data)

    async def delete_webhook(self, webhook_id: str) -> Dict[str, Any]:
        """Delete a webhook"""
        return await self._make_request("DELETE", f"/webhooks/{webhook_id}")

    # Payments endpoints
    async def list_payments(
        self,
        take: int = 250,
        skip: int = 0
    ) -> Dict[str, Any]:
        """List payments"""
        params = {"take": take, "skip": skip}
        return await self._make_request("GET", "/payments", params=params)

    async def get_payment(self, payment_id: int) -> Dict[str, Any]:
        """Get payment by ID"""
        return await self._make_request("GET", f"/payments/{payment_id}")

    # ===== SLOTS/AVAILABILITY ENDPOINTS (v2) =====
    
    async def get_available_slots(
        self,
        event_type_id: str,
        start_time: str,
        end_time: str,
        timezone: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get available time slots for an event type"""
        params = {
            "eventTypeId": event_type_id,
            "startTime": start_time,
            "endTime": end_time
        }
        if timezone:
            params["timeZone"] = timezone
        return await self._make_request("GET", "/slots", params=params)

    async def reserve_slot(self, slot_data: Dict[str, Any]) -> Dict[str, Any]:
        """Reserve a time slot"""
        return await self._make_request("POST", "/slots", json_data=slot_data)

    async def get_reserved_slot(self, slot_id: str) -> Dict[str, Any]:
        """Get reserved slot details"""
        return await self._make_request("GET", f"/slots/{slot_id}")

    async def update_reserved_slot(self, slot_id: str, slot_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update reserved slot"""
        return await self._make_request("PATCH", f"/slots/{slot_id}", json_data=slot_data)

    async def delete_reserved_slot(self, slot_id: str) -> Dict[str, Any]:
        """Delete/release reserved slot"""
        return await self._make_request("DELETE", f"/slots/{slot_id}")

    # ===== CALENDAR ENDPOINTS =====
    
    async def get_busy_times(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Get busy times from calendars"""
        # params already provided as dict
        return await self._make_request("GET", "/calendars/busy", params=params)
    
    async def list_calendars(self) -> Dict[str, Any]:
        """Get all connected calendars"""
        return await self._make_request("GET", "/calendars")
    
    async def get_oauth_connect_url(self, calendar_type: str) -> Dict[str, Any]:
        """Get OAuth URL for calendar connection"""
        return await self._make_request("GET", f"/calendars/{calendar_type}/connect")
    
    # ===== CONFERENCING ENDPOINTS =====
    
    async def connect_conferencing_app(self, app_data: Dict[str, Any]) -> Dict[str, Any]:
        """Connect conferencing application"""
        return await self._make_request("POST", "/conferencing/connect", json_data=app_data)
    
    async def list_conferencing_apps(self) -> Dict[str, Any]:
        """List connected conferencing applications"""
        return await self._make_request("GET", "/conferencing")
    
    async def set_default_conferencing_app(self, app_data: Dict[str, Any]) -> Dict[str, Any]:
        """Set default conferencing application"""
        return await self._make_request("POST", "/conferencing/default", json_data=app_data)
    
    async def get_default_conferencing_app(self) -> Dict[str, Any]:
        """Get default conferencing application"""
        return await self._make_request("GET", "/conferencing/default")
    
    async def disconnect_conferencing_app(self, app_id: str) -> Dict[str, Any]:
        """Disconnect conferencing application"""
        return await self._make_request("DELETE", f"/conferencing/{app_id}")

    # ===== ENHANCED BOOKING ENDPOINTS =====
    
    async def get_booking_recordings(self, booking_id: str) -> Dict[str, Any]:
        """Get all recordings for a booking"""
        return await self._make_request("GET", f"/bookings/{booking_id}/recordings")
    
    async def get_booking_transcripts(self, booking_id: str) -> Dict[str, Any]:
        """Get transcript download links for a booking"""
        return await self._make_request("GET", f"/bookings/{booking_id}/transcripts")
    
    async def reschedule_booking(self, booking_id: str, reschedule_data: Dict[str, Any]) -> Dict[str, Any]:
        """Reschedule a booking"""
        return await self._make_request("POST", f"/bookings/{booking_id}/reschedule", json_data=reschedule_data)
    
    async def mark_booking_absence(self, booking_id: str, absence_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mark booking absence"""
        return await self._make_request("POST", f"/bookings/{booking_id}/absence", json_data=absence_data)
    
    async def reassign_booking_auto(self, booking_id: str) -> Dict[str, Any]:
        """Reassign booking to auto-selected host"""
        return await self._make_request("POST", f"/bookings/{booking_id}/reassign/auto")
    
    async def reassign_booking_specific(self, booking_id: str, host_data: Dict[str, Any]) -> Dict[str, Any]:
        """Reassign booking to specific host"""
        return await self._make_request("POST", f"/bookings/{booking_id}/reassign/specific", json_data=host_data)
    
    async def confirm_booking(self, booking_id: str) -> Dict[str, Any]:
        """Confirm a booking"""
        return await self._make_request("POST", f"/bookings/{booking_id}/confirm")
    
    async def decline_booking(self, booking_id: str, decline_data: Dict[str, Any]) -> Dict[str, Any]:
        """Decline a booking"""
        return await self._make_request("POST", f"/bookings/{booking_id}/decline", json_data=decline_data)
    
    async def get_booking_calendar_links(self, booking_id: str) -> Dict[str, Any]:
        """Get 'Add to Calendar' links for a booking"""
        return await self._make_request("GET", f"/bookings/{booking_id}/calendar-links")


# Create a singleton instance
calcom_service = CalcomService()
