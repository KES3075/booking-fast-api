from pydantic import BaseModel, Field, HttpUrl, EmailStr
from datetime import datetime
from typing import Optional, List, Dict, Any, Union
from enum import Enum
from app.schemas.base import BaseSchema, TimestampMixin


# User Schemas
class UserBase(BaseModel):
    username: Optional[str] = None
    name: str
    email: str
    bio: Optional[str] = None
    avatar: Optional[str] = None
    timezone: Optional[str] = None
    week_start: Optional[str] = "Sunday"
    app_theme: Optional[str] = None
    theme: Optional[str] = None
    locale: Optional[str] = None
    time_format: Optional[int] = 12
    brand_color: Optional[str] = None
    dark_brand_color: Optional[str] = None


class UserCreate(UserBase):
    calcom_user_id: int


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    bio: Optional[str] = None
    timezone: Optional[str] = None
    brand_color: Optional[str] = None


class User(UserBase, TimestampMixin, BaseSchema):
    id: str
    calcom_user_id: int
    verified: bool = False
    plan: Optional[str] = None


# Event Type Schemas
class EventTypeBase(BaseModel):
    title: str
    slug: Optional[str] = None
    description: Optional[str] = None
    length: int  # in minutes
    hidden: bool = False
    locations: Optional[List[Dict[str, Any]]] = None
    before_event_buffer: int = 0
    after_event_buffer: int = 0
    minimum_booking_notice: int = 120
    require_confirmation: bool = False
    disable_guests: bool = False


class EventTypeCreate(EventTypeBase):
    calcom_event_type_id: int
    user_id: str


class EventTypeUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    length: Optional[int] = None
    hidden: Optional[bool] = None
    locations: Optional[List[Dict[str, Any]]] = None


class EventType(EventTypeBase, TimestampMixin, BaseSchema):
    id: str
    calcom_event_type_id: int
    user_id: str
    position: int = 0


# Booking Schemas
class BookingBase(BaseModel):
    title: str
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    attendees: Optional[List[Dict[str, Any]]] = None
    location: Optional[str] = None
    responses: Optional[Dict[str, Any]] = None


class BookingCreate(BookingBase):
    calcom_booking_id: int
    uid: str
    user_id: str
    event_type_id: str


class BookingUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    status: Optional[str] = None


class Booking(BookingBase, TimestampMixin, BaseSchema):
    id: str
    calcom_booking_id: int
    uid: str
    user_id: str
    event_type_id: str
    status: str = "ACCEPTED"
    confirmed: bool = False
    paid: bool = False


# Schedule Schemas
class ScheduleBase(BaseModel):
    name: str
    timezone: Optional[str] = None
    availability: Optional[List[Dict[str, Any]]] = None


class ScheduleCreate(ScheduleBase):
    calcom_schedule_id: int
    user_id: str


class Schedule(ScheduleBase, TimestampMixin, BaseSchema):
    id: str
    calcom_schedule_id: int
    user_id: str


# Team Schemas
class TeamBase(BaseModel):
    name: str
    slug: Optional[str] = None
    bio: Optional[str] = None
    logo: Optional[str] = None
    brand_color: Optional[str] = None
    time_zone: Optional[str] = None


class TeamCreate(TeamBase):
    calcom_team_id: int


class Team(TeamBase, TimestampMixin, BaseSchema):
    id: str
    calcom_team_id: int
    hide_booking_url: bool = False


# Availability Schemas
class AvailabilityBase(BaseModel):
    days: List[int]  # Array of day numbers (0-6)
    start_time: datetime
    end_time: datetime
    date: Optional[datetime] = None


class AvailabilityCreate(AvailabilityBase):
    calcom_availability_id: int
    user_id: str
    event_type_id: Optional[str] = None


class Availability(AvailabilityBase, TimestampMixin, BaseSchema):
    id: str
    calcom_availability_id: int
    user_id: str


# Webhook Schemas
class WebhookBase(BaseModel):
    subscriber_url: str
    payload_template: Optional[str] = None
    active: bool = True
    event_triggers: Optional[List[str]] = None
    secret: Optional[str] = None


class WebhookCreate(WebhookBase):
    calcom_webhook_id: str
    user_id: Optional[str] = None
    team_id: Optional[str] = None


class Webhook(WebhookBase, TimestampMixin, BaseSchema):
    id: str
    calcom_webhook_id: str


# Enums for better type safety
class BookingStatus(str, Enum):
    ACCEPTED = "ACCEPTED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"
    PENDING = "PENDING"

class MembershipRole(str, Enum):
    OWNER = "OWNER"
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"

class EventTypeKind(str, Enum):
    SOLO = "solo"
    GROUP = "group"
    COLLECTIVE = "collective"
    ROUND_ROBIN = "round_robin"

class AuthType(str, Enum):
    API_KEY = "api_key"
    OAUTH_CLIENT = "oauth_client"
    MANAGED_USER = "managed_user"

# ===== USER LEGACY SCHEMAS =====

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    username: Optional[str] = None
    time_zone: Optional[str] = "UTC"
    week_start: Optional[str] = "Sunday"
    time_format: Optional[int] = 12
    locale: Optional[str] = "en"

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    time_zone: Optional[str] = None
    week_start: Optional[str] = None
    time_format: Optional[int] = None
    locale: Optional[str] = None

# ===== PLATFORM API SCHEMAS =====

class ManagedUserCreate(BaseModel):
    email: EmailStr
    name: str
    username: Optional[str] = None
    time_zone: Optional[str] = Field(default="UTC", description="Timezone in IANA format")
    week_start: Optional[str] = Field(default="Sunday", description="Week start day")
    time_format: Optional[int] = Field(default=12, description="12 or 24 hour format")
    default_schedule_id: Optional[int] = None
    locale: Optional[str] = Field(default="en", description="Locale code")

class ManagedUserUpdate(BaseModel):
    name: Optional[str] = None
    username: Optional[str] = None
    time_zone: Optional[str] = None
    week_start: Optional[str] = None
    time_format: Optional[int] = None
    locale: Optional[str] = None

class ManagedUserResponse(BaseModel):
    id: str
    email: EmailStr
    name: str
    username: Optional[str] = None
    time_zone: str
    access_token: str
    refresh_token: str
    created_at: datetime
    updated_at: datetime

class TokenRefreshRequest(BaseModel):
    refresh_token: str = Field(..., description="Refresh token to exchange for new tokens")

class TokenRefreshResponse(BaseModel):
    access_token: str
    refresh_token: str
    expires_in: int
    token_type: str = "Bearer"

# ===== ORGANIZATION API SCHEMAS =====

class OrganizationUserCreate(BaseModel):
    email: EmailStr
    name: str
    username: Optional[str] = None
    time_zone: Optional[str] = "UTC"
    role: Optional[MembershipRole] = MembershipRole.MEMBER

class OrganizationUserUpdate(BaseModel):
    name: Optional[str] = None
    username: Optional[str] = None
    time_zone: Optional[str] = None
    role: Optional[MembershipRole] = None

class OrganizationTeamCreate(BaseModel):
    name: str
    slug: str
    logo: Optional[str] = None
    bio: Optional[str] = None
    hide_booking_url: Optional[bool] = False
    brand_color: Optional[str] = None
    dark_brand_color: Optional[str] = None

class OrganizationTeamUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    logo: Optional[str] = None
    bio: Optional[str] = None
    hide_booking_url: Optional[bool] = None
    brand_color: Optional[str] = None

class OrganizationMembershipCreate(BaseModel):
    team_id: str
    user_id: str
    role: MembershipRole = MembershipRole.MEMBER
    accepted: Optional[bool] = True

class OrganizationMembershipUpdate(BaseModel):
    role: Optional[MembershipRole] = None
    accepted: Optional[bool] = None

# ===== EVENT TYPE SCHEMAS =====

class EventTypeLocation(BaseModel):
    type: str = Field(..., description="Location type (zoom, google_meet, phone, etc.)")
    phone: Optional[str] = None
    link: Optional[str] = None
    address: Optional[str] = None
    display_location_publicly: Optional[bool] = False

class EventTypeBookingField(BaseModel):
    name: str
    type: str = Field(..., description="Field type (text, textarea, select, etc.)")
    label: str
    required: bool = False
    placeholder: Optional[str] = None
    options: Optional[List[str]] = None

class EventTypeCreateV2(BaseModel):
    title: str
    slug: str
    length: int = Field(..., gt=0, description="Duration in minutes")
    description: Optional[str] = None
    locations: Optional[List[EventTypeLocation]] = []
    booking_fields: Optional[List[EventTypeBookingField]] = []
    require_confirmation: Optional[bool] = False
    disable_guests: Optional[bool] = False
    minimum_booking_notice: Optional[int] = Field(default=120, description="Minutes before booking")
    before_event_buffer: Optional[int] = Field(default=0, description="Buffer before event in minutes")
    after_event_buffer: Optional[int] = Field(default=0, description="Buffer after event in minutes")
    seats_per_time_slot: Optional[int] = None
    seats_show_attendees: Optional[bool] = None
    only_show_first_available_slot: Optional[bool] = False
    offset_start: Optional[int] = 0

class EventTypeUpdateV2(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    length: Optional[int] = Field(None, gt=0)
    description: Optional[str] = None
    locations: Optional[List[EventTypeLocation]] = None
    booking_fields: Optional[List[EventTypeBookingField]] = None
    require_confirmation: Optional[bool] = None
    disable_guests: Optional[bool] = None
    minimum_booking_notice: Optional[int] = None
    before_event_buffer: Optional[int] = None
    after_event_buffer: Optional[int] = None

# ===== BOOKING SCHEMAS =====

class BookingAttendee(BaseModel):
    name: str
    email: EmailStr
    time_zone: str
    locale: Optional[str] = "en"

class BookingCreateV2(BaseModel):
    event_type_id: int
    start: datetime = Field(..., description="Start time in ISO 8601 format")
    responses: Dict[str, Any] = Field(default_factory=dict, description="Booking form responses")
    time_zone: str
    language: Optional[str] = "en"
    title: Optional[str] = None
    attendees: Optional[List[BookingAttendee]] = []
    guests: Optional[List[EmailStr]] = []
    location: Optional[str] = None
    booking_uid: Optional[str] = None

class BookingUpdateV2(BaseModel):
    title: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    status: Optional[BookingStatus] = None
    location: Optional[str] = None
    reschedule_reason: Optional[str] = None
    cancellation_reason: Optional[str] = None

class BookingRescheduleRequest(BaseModel):
    start: datetime = Field(..., description="New start time")
    reschedule_reason: Optional[str] = None

class BookingReassignRequest(BaseModel):
    user_id: Optional[str] = None  # For specific reassignment
    reason: Optional[str] = None

class BookingDeclineRequest(BaseModel):
    reason: str = Field(..., description="Reason for declining the booking")

# ===== SLOT SCHEMAS =====

class SlotAvailabilityRequest(BaseModel):
    event_type_id: str
    start_time: datetime = Field(..., description="Start of availability window")
    end_time: datetime = Field(..., description="End of availability window")
    time_zone: Optional[str] = "UTC"

class SlotReservationRequest(BaseModel):
    event_type_id: str
    slot_time: datetime = Field(..., description="Exact slot time to reserve")
    duration: int = Field(..., gt=0, description="Duration in minutes")
    time_zone: Optional[str] = "UTC"

class SlotReservationUpdate(BaseModel):
    slot_time: Optional[datetime] = None
    duration: Optional[int] = Field(None, gt=0)

# ===== SCHEDULE SCHEMAS =====

class ScheduleAvailability(BaseModel):
    days: List[int] = Field(..., description="Days of week (0=Sunday, 6=Saturday)")
    start_time: str = Field(..., description="Start time in HH:MM format")
    end_time: str = Field(..., description="End time in HH:MM format")
    date: Optional[datetime] = None  # For date overrides

class ScheduleCreateV2(BaseModel):
    name: str
    time_zone: str
    availability: List[ScheduleAvailability]

class ScheduleUpdateV2(BaseModel):
    name: Optional[str] = None
    time_zone: Optional[str] = None
    availability: Optional[List[ScheduleAvailability]] = None

# ===== WEBHOOK SCHEMAS =====

class WebhookCreateV2(BaseModel):
    subscriber_url: HttpUrl = Field(..., description="URL to receive webhook events")
    event_triggers: List[str] = Field(..., description="List of events to subscribe to")
    active: Optional[bool] = True
    secret: Optional[str] = None
    payload_template: Optional[str] = None

class WebhookUpdateV2(BaseModel):
    subscriber_url: Optional[HttpUrl] = None
    event_triggers: Optional[List[str]] = None
    active: Optional[bool] = None
    secret: Optional[str] = None
    payload_template: Optional[str] = None

# ===== TEAM SCHEMAS =====

class TeamCreateV2(BaseModel):
    name: str
    slug: Optional[str] = None
    logo: Optional[str] = None
    bio: Optional[str] = None
    hide_booking_url: Optional[bool] = False
    brand_color: Optional[str] = None
    dark_brand_color: Optional[str] = None
    time_zone: Optional[str] = "UTC"

class TeamUpdateV2(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    logo: Optional[str] = None
    bio: Optional[str] = None
    hide_booking_url: Optional[bool] = None
    brand_color: Optional[str] = None
    dark_brand_color: Optional[str] = None

class TeamMembershipCreateV2(BaseModel):
    user_id: str
    role: MembershipRole = MembershipRole.MEMBER
    accepted: Optional[bool] = True

class TeamMembershipUpdateV2(BaseModel):
    role: Optional[MembershipRole] = None
    accepted: Optional[bool] = None

# ===== CONFERENCING SCHEMAS =====

class ConferencingAppConnect(BaseModel):
    type: str = Field(..., description="Conferencing app type (zoom, google_meet, etc.)")
    app_id: Optional[str] = None
    credentials: Optional[Dict[str, str]] = None

class ConferencingAppDefault(BaseModel):
    type: str = Field(..., description="Conferencing app type to set as default")

# ===== CALENDAR SCHEMAS =====

class CalendarConnect(BaseModel):
    type: str = Field(..., description="Calendar type (google, outlook, apple)")
    credentials: Optional[Dict[str, str]] = None

class CalendarBusyTimeRequest(BaseModel):
    start: datetime
    end: datetime
    calendars: Optional[List[str]] = None

# ===== RESPONSE SCHEMAS =====

class CalcomApiResponse(BaseModel):
    data: Optional[Any] = None
    message: Optional[str] = None
    error: Optional[str] = None

class PaginatedResponse(BaseModel):
    data: List[Any]
    pagination: Optional[Dict[str, Any]] = None

class ApiError(BaseModel):
    message: str
    details: Optional[Dict[str, Any]] = None
    status_code: int

class SuccessResponse(BaseModel):
    success: bool = True
    message: str
    data: Optional[Any] = None

# Legacy schemas for backward compatibility
CreateBookingRequest = BookingCreateV2
CreateEventTypeRequest = EventTypeCreateV2
UpdateAvailabilityRequest = ScheduleCreateV2
