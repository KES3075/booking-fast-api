from pydantic import BaseModel, Field, HttpUrl
from datetime import datetime
from typing import Optional, List, Dict, Any
from app.schemas.base import BaseSchema, TimestampMixin


# User Schemas
class UserBase(BaseModel):
    name: str
    email: str
    scheduling_url: Optional[str] = None
    timezone: Optional[str] = None
    avatar_url: Optional[str] = None


class UserCreate(UserBase):
    calendly_user_uri: str


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    scheduling_url: Optional[str] = None
    timezone: Optional[str] = None
    avatar_url: Optional[str] = None


class User(UserBase, TimestampMixin, BaseSchema):
    id: str
    calendly_user_uri: str


# Event Type Schemas
class EventTypeBase(BaseModel):
    name: str
    slug: Optional[str] = None
    duration: Optional[int] = None
    description_plain: Optional[str] = None
    description_html: Optional[str] = None
    scheduling_url: Optional[str] = None
    color: Optional[str] = None
    active: bool = True
    kind: Optional[str] = None
    pooling_type: Optional[str] = None
    type: Optional[str] = None


class EventTypeCreate(EventTypeBase):
    calendly_event_type_uri: str
    user_id: str


class EventTypeUpdate(BaseModel):
    name: Optional[str] = None
    duration: Optional[int] = None
    description_plain: Optional[str] = None
    description_html: Optional[str] = None
    active: Optional[bool] = None


class EventType(EventTypeBase, TimestampMixin, BaseSchema):
    id: str
    calendly_event_type_uri: str
    user_id: str


# Scheduled Event Schemas
class ScheduledEventBase(BaseModel):
    name: str
    status: Optional[str] = None
    start_time: datetime
    end_time: datetime
    event_memberships_uri: Optional[str] = None
    event_guests_uri: Optional[str] = None
    location: Optional[Dict[str, Any]] = None
    invitees_counter: Optional[Dict[str, Any]] = None


class ScheduledEventCreate(ScheduledEventBase):
    calendly_event_uri: str
    user_id: str
    event_type_id: str


class ScheduledEventUpdate(BaseModel):
    name: Optional[str] = None
    status: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None


class ScheduledEvent(ScheduledEventBase, TimestampMixin, BaseSchema):
    id: str
    calendly_event_uri: str
    user_id: str
    event_type_id: str


# Invitee Schemas
class InviteeBase(BaseModel):
    name: str
    email: str
    status: Optional[str] = None
    timezone: Optional[str] = None
    text_reminder_number: Optional[str] = None
    rescheduled: bool = False
    old_invitee_uri: Optional[str] = None
    new_invitee_uri: Optional[str] = None
    cancel_url: Optional[str] = None
    reschedule_url: Optional[str] = None
    routing_form_submission: Optional[str] = None
    tracking: Optional[Dict[str, Any]] = None
    questions_and_answers: Optional[Dict[str, Any]] = None
    payment: Optional[Dict[str, Any]] = None
    no_show: Optional[Dict[str, Any]] = None
    reconfirmation: Optional[Dict[str, Any]] = None


class InviteeCreate(InviteeBase):
    calendly_invitee_uri: str
    scheduled_event_id: str


class InviteeUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    status: Optional[str] = None
    timezone: Optional[str] = None


class Invitee(InviteeBase, TimestampMixin, BaseSchema):
    id: str
    calendly_invitee_uri: str
    scheduled_event_id: str


# Organization Schemas
class OrganizationBase(BaseModel):
    name: str
    slug: Optional[str] = None


class OrganizationCreate(OrganizationBase):
    calendly_org_uri: str


class Organization(OrganizationBase, TimestampMixin, BaseSchema):
    id: str
    calendly_org_uri: str


# Organization Membership Schemas
class OrganizationMembershipBase(BaseModel):
    organization_uri: Optional[str] = None
    user_uri: Optional[str] = None
    user_name: Optional[str] = None
    user_email: Optional[str] = None
    role: Optional[str] = None


class OrganizationMembershipCreate(OrganizationMembershipBase):
    calendly_membership_uri: str


class OrganizationMembership(OrganizationMembershipBase, TimestampMixin, BaseSchema):
    id: str
    calendly_membership_uri: str


# Webhook Subscription Schemas
class WebhookSubscriptionBase(BaseModel):
    callback_url: str
    created_by_user_uri: Optional[str] = None
    scope: Optional[str] = None
    organization_uri: Optional[str] = None
    user_uri: Optional[str] = None
    events: Optional[List[str]] = None
    state: Optional[str] = None


class WebhookSubscriptionCreate(WebhookSubscriptionBase):
    calendly_webhook_uri: str


class WebhookSubscription(WebhookSubscriptionBase, TimestampMixin, BaseSchema):
    id: str
    calendly_webhook_uri: str


# Routing Form Schemas
class RoutingFormBase(BaseModel):
    organization_uri: Optional[str] = None
    name: str
    status: Optional[str] = None
    published_url: Optional[str] = None
    questions: Optional[Dict[str, Any]] = None


class RoutingFormCreate(RoutingFormBase):
    calendly_routing_form_uri: str


class RoutingForm(RoutingFormBase, TimestampMixin, BaseSchema):
    id: str
    calendly_routing_form_uri: str


# API Response Schemas
class CalendlyApiResponse(BaseModel):
    collection: Optional[List[Dict[str, Any]]] = None
    pagination: Optional[Dict[str, Any]] = None
    resource: Optional[Dict[str, Any]] = None


class ApiError(BaseModel):
    message: str
    details: Optional[Dict[str, Any]] = None


class SuccessResponse(BaseModel):
    success: bool = True
    message: str
    data: Optional[Any] = None
