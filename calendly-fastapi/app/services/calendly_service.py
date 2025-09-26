import httpx
import logging
from typing import Optional, Dict, Any, List
from app.core.config import settings
from app.schemas.calendly import CalendlyApiResponse

logger = logging.getLogger(__name__)


class CalendlyService:
    def __init__(self):
        self.base_url = settings.calendly_api_base_url
        self.headers = {
            "Authorization": f"Bearer {settings.calendly_api_token}",
            "Content-Type": "application/json"
        }
        self.timeout = httpx.Timeout(30.0)

    async def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Make an HTTP request to Calendly API"""
        url = f"{self.base_url}{endpoint}"
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.request(
                    method=method,
                    url=url,
                    headers=self.headers,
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

    # User endpoints
    async def get_current_user(self) -> Dict[str, Any]:
        """Get current user information"""
        return await self._make_request("GET", "/users/me")

    async def get_user(self, user_uri: str) -> Dict[str, Any]:
        """Get user information by URI"""
        return await self._make_request("GET", f"/users/{user_uri}")

    # Event Types endpoints
    async def list_event_types(
        self, 
        user: Optional[str] = None,
        organization: Optional[str] = None,
        count: int = 20,
        page_token: Optional[str] = None,
        sort: Optional[str] = None,
        active: Optional[bool] = None
    ) -> Dict[str, Any]:
        """List event types"""
        params = {"count": count}
        
        if user:
            params["user"] = user
        if organization:
            params["organization"] = organization
        if page_token:
            params["page_token"] = page_token
        if sort:
            params["sort"] = sort
        if active is not None:
            params["active"] = str(active).lower()
            
        return await self._make_request("GET", "/event_types", params=params)

    async def get_event_type(self, event_type_uuid: str) -> Dict[str, Any]:
        """Get event type by UUID"""
        return await self._make_request("GET", f"/event_types/{event_type_uuid}")

    async def list_available_times(
        self,
        event_type: str,
        start_time: str,
        end_time: str
    ) -> Dict[str, Any]:
        """List available times for an event type"""
        params = {
            "event_type": event_type,
            "start_time": start_time,
            "end_time": end_time
        }
        return await self._make_request("GET", "/event_type_available_times", params=params)

    # Scheduled Events endpoints
    async def list_scheduled_events(
        self,
        user: Optional[str] = None,
        organization: Optional[str] = None,
        invitee_email: Optional[str] = None,
        status: Optional[str] = None,
        min_start_time: Optional[str] = None,
        max_start_time: Optional[str] = None,
        count: int = 20,
        page_token: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List scheduled events"""
        params = {"count": count}
        
        if user:
            params["user"] = user
        if organization:
            params["organization"] = organization
        if invitee_email:
            params["invitee_email"] = invitee_email
        if status:
            params["status"] = status
        if min_start_time:
            params["min_start_time"] = min_start_time
        if max_start_time:
            params["max_start_time"] = max_start_time
        if page_token:
            params["page_token"] = page_token
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", "/scheduled_events", params=params)

    async def get_scheduled_event(self, event_uuid: str) -> Dict[str, Any]:
        """Get scheduled event by UUID"""
        return await self._make_request("GET", f"/scheduled_events/{event_uuid}")

    async def cancel_scheduled_event(self, event_uuid: str, reason: Optional[str] = None) -> Dict[str, Any]:
        """Cancel a scheduled event"""
        json_data = {}
        if reason:
            json_data["reason"] = reason
        return await self._make_request("DELETE", f"/scheduled_events/{event_uuid}", json_data=json_data)

    # Invitees endpoints
    async def list_event_invitees(
        self, 
        event_uuid: str,
        count: int = 100,
        page_token: Optional[str] = None,
        email: Optional[str] = None,
        status: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List invitees for a specific event"""
        params = {"count": count}
        
        if page_token:
            params["page_token"] = page_token
        if email:
            params["email"] = email
        if status:
            params["status"] = status
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", f"/scheduled_events/{event_uuid}/invitees", params=params)

    async def get_invitee(self, invitee_uuid: str) -> Dict[str, Any]:
        """Get invitee by UUID"""
        return await self._make_request("GET", f"/scheduled_events/invitees/{invitee_uuid}")

    async def create_invitee_no_show(self, invitee_uuid: str) -> Dict[str, Any]:
        """Mark an invitee as no-show"""
        return await self._make_request("POST", f"/invitee_no_shows", json_data={"invitee": invitee_uuid})

    async def delete_invitee_no_show(self, invitee_uuid: str) -> Dict[str, Any]:
        """Remove no-show mark from an invitee"""
        return await self._make_request("DELETE", f"/invitee_no_shows/{invitee_uuid}")

    # Organizations endpoints
    async def list_organizations(
        self, 
        count: int = 20,
        page_token: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List organizations the user belongs to"""
        params = {"count": count}
        
        if page_token:
            params["page_token"] = page_token
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", "/organizations", params=params)

    async def get_organization(self, org_uuid: str) -> Dict[str, Any]:
        """Get organization by UUID"""
        return await self._make_request("GET", f"/organizations/{org_uuid}")

    async def list_organization_memberships(
        self,
        organization: str,
        count: int = 20,
        page_token: Optional[str] = None,
        email: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List organization memberships"""
        params = {
            "organization": organization,
            "count": count
        }
        
        if page_token:
            params["page_token"] = page_token
        if email:
            params["email"] = email
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", "/organization_memberships", params=params)

    async def get_organization_membership(self, membership_uuid: str) -> Dict[str, Any]:
        """Get organization membership by UUID"""
        return await self._make_request("GET", f"/organization_memberships/{membership_uuid}")

    # Webhook Subscriptions endpoints
    async def create_webhook_subscription(
        self,
        url: str,
        events: List[str],
        organization: Optional[str] = None,
        user: Optional[str] = None,
        scope: str = "user"
    ) -> Dict[str, Any]:
        """Create a webhook subscription"""
        json_data = {
            "url": url,
            "events": events,
            "scope": scope
        }
        
        if organization:
            json_data["organization"] = organization
        if user:
            json_data["user"] = user
            
        return await self._make_request("POST", "/webhook_subscriptions", json_data=json_data)

    async def list_webhook_subscriptions(
        self,
        organization: Optional[str] = None,
        user: Optional[str] = None,
        scope: Optional[str] = None,
        count: int = 20,
        page_token: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List webhook subscriptions"""
        params = {"count": count}
        
        if organization:
            params["organization"] = organization
        if user:
            params["user"] = user
        if scope:
            params["scope"] = scope
        if page_token:
            params["page_token"] = page_token
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", "/webhook_subscriptions", params=params)

    async def get_webhook_subscription(self, webhook_uuid: str) -> Dict[str, Any]:
        """Get webhook subscription by UUID"""
        return await self._make_request("GET", f"/webhook_subscriptions/{webhook_uuid}")

    async def delete_webhook_subscription(self, webhook_uuid: str) -> Dict[str, Any]:
        """Delete webhook subscription"""
        return await self._make_request("DELETE", f"/webhook_subscriptions/{webhook_uuid}")

    # Routing Forms endpoints
    async def list_routing_forms(
        self,
        organization: str,
        count: int = 20,
        page_token: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List routing forms"""
        params = {
            "organization": organization,
            "count": count
        }
        
        if page_token:
            params["page_token"] = page_token
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", "/routing_forms", params=params)

    async def get_routing_form(self, form_uuid: str) -> Dict[str, Any]:
        """Get routing form by UUID"""
        return await self._make_request("GET", f"/routing_forms/{form_uuid}")

    async def list_routing_form_submissions(
        self,
        form_uuid: str,
        count: int = 20,
        page_token: Optional[str] = None,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """List routing form submissions"""
        params = {"count": count}
        
        if page_token:
            params["page_token"] = page_token
        if sort:
            params["sort"] = sort
            
        return await self._make_request("GET", f"/routing_forms/{form_uuid}/submissions", params=params)

    async def get_routing_form_submission(self, submission_uuid: str) -> Dict[str, Any]:
        """Get routing form submission by UUID"""
        return await self._make_request("GET", f"/routing_form_submissions/{submission_uuid}")


# Create a singleton instance
calendly_service = CalendlyService()
