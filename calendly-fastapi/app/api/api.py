from fastapi import APIRouter

from app.api.routes import (
    users,
    event_types,
    scheduled_events,
    invitees,
    organizations,
    webhooks,
    routing_forms
)

api_router = APIRouter()

# Include all route modules
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(event_types.router, prefix="/event-types", tags=["event-types"])
api_router.include_router(scheduled_events.router, prefix="/scheduled-events", tags=["scheduled-events"])
api_router.include_router(invitees.router, prefix="/invitees", tags=["invitees"])
api_router.include_router(organizations.router, prefix="/organizations", tags=["organizations"])
api_router.include_router(webhooks.router, prefix="/webhooks", tags=["webhooks"])
api_router.include_router(routing_forms.router, prefix="/routing-forms", tags=["routing-forms"])
