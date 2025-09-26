from sqlalchemy import Column, String, DateTime, Text, Boolean, Integer, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import uuid


class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_user_uri = Column(String, unique=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    scheduling_url = Column(String)
    timezone = Column(String)
    avatar_url = Column(String)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    event_types = relationship("EventType", back_populates="user")
    scheduled_events = relationship("ScheduledEvent", back_populates="user")


class EventType(Base):
    __tablename__ = "event_types"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_event_type_uri = Column(String, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    name = Column(String, nullable=False)
    slug = Column(String, index=True)
    duration = Column(Integer)  # in minutes
    description_plain = Column(Text)
    description_html = Column(Text)
    scheduling_url = Column(String)
    color = Column(String)
    active = Column(Boolean, default=True)
    kind = Column(String)  # solo, group, collective, round_robin
    pooling_type = Column(String)
    type = Column(String)  # StandardEventType, etc.
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="event_types")
    scheduled_events = relationship("ScheduledEvent", back_populates="event_type")


class ScheduledEvent(Base):
    __tablename__ = "scheduled_events"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_event_uri = Column(String, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    event_type_id = Column(String, ForeignKey("event_types.id"))
    name = Column(String, nullable=False)
    status = Column(String)  # active, canceled
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    event_memberships_uri = Column(String)
    event_guests_uri = Column(String)
    location = Column(JSON)  # Store location data as JSON
    invitees_counter = Column(JSON)  # Store invitees counter as JSON
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="scheduled_events")
    event_type = relationship("EventType", back_populates="scheduled_events")
    invitees = relationship("Invitee", back_populates="scheduled_event")


class Invitee(Base):
    __tablename__ = "invitees"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_invitee_uri = Column(String, unique=True, index=True)
    scheduled_event_id = Column(String, ForeignKey("scheduled_events.id"))
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    status = Column(String)  # active, canceled
    timezone = Column(String)
    text_reminder_number = Column(String)
    rescheduled = Column(Boolean, default=False)
    old_invitee_uri = Column(String)
    new_invitee_uri = Column(String)
    cancel_url = Column(String)
    reschedule_url = Column(String)
    routing_form_submission = Column(String)
    tracking = Column(JSON)
    questions_and_answers = Column(JSON)
    payment = Column(JSON)
    no_show = Column(JSON)
    reconfirmation = Column(JSON)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    scheduled_event = relationship("ScheduledEvent", back_populates="invitees")


class Organization(Base):
    __tablename__ = "organizations"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_org_uri = Column(String, unique=True, index=True)
    name = Column(String, nullable=False)
    slug = Column(String, index=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class OrganizationMembership(Base):
    __tablename__ = "organization_memberships"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_membership_uri = Column(String, unique=True, index=True)
    organization_uri = Column(String)
    user_uri = Column(String)
    user_name = Column(String)
    user_email = Column(String)
    role = Column(String)  # admin, user, etc.
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class WebhookSubscription(Base):
    __tablename__ = "webhook_subscriptions"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_webhook_uri = Column(String, unique=True, index=True)
    callback_url = Column(String, nullable=False)
    created_by_user_uri = Column(String)
    scope = Column(String)  # user, organization
    organization_uri = Column(String)
    user_uri = Column(String)
    events = Column(JSON)  # List of subscribed events
    state = Column(String)  # active, disabled
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class RoutingForm(Base):
    __tablename__ = "routing_forms"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calendly_routing_form_uri = Column(String, unique=True, index=True)
    organization_uri = Column(String)
    name = Column(String, nullable=False)
    status = Column(String)  # published, unpublished
    published_url = Column(String)
    questions = Column(JSON)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
