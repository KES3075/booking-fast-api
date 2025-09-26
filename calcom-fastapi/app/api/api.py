from fastapi import APIRouter

from app.api.routes import (
    users,
    event_types,
    bookings,
    schedules,
    availability,
    teams,
    webhooks,
    platform,
    organizations,
    slots
)

api_router = APIRouter()

# Include all route modules - Cal.com API v2 structure
api_router.include_router(platform.router, prefix="/platform", tags=["platform"])
api_router.include_router(organizations.router, prefix="/orgs", tags=["organizations"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(event_types.router, prefix="/event-types", tags=["event-types"])
api_router.include_router(bookings.router, prefix="/bookings", tags=["bookings"])
api_router.include_router(schedules.router, prefix="/schedules", tags=["schedules"])
api_router.include_router(availability.router, prefix="/availability", tags=["availability"])
api_router.include_router(slots.router, prefix="/slots", tags=["slots"])
api_router.include_router(teams.router, prefix="/teams", tags=["teams"])
api_router.include_router(webhooks.router, prefix="/webhooks", tags=["webhooks"])
