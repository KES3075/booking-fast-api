from sqlalchemy import Column, String, DateTime, Text, Boolean, Integer, JSON, ForeignKey, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base
import uuid


class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_user_id = Column(Integer, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    bio = Column(Text)
    avatar = Column(String)
    timezone = Column(String)
    week_start = Column(String, default="Sunday")
    app_theme = Column(String)
    theme = Column(String)
    default_schedule_id = Column(Integer)
    locale = Column(String)
    time_format = Column(Integer, default=12)
    brand_color = Column(String)
    dark_brand_color = Column(String)
    allow_dynamic_booking = Column(Boolean, default=True)
    away = Column(Boolean, default=False)
    created_date = Column(DateTime, default=func.now())
    verified = Column(Boolean, default=False)
    invite_token = Column(String)
    two_factor_secret = Column(String)
    two_factor_enabled = Column(Boolean, default=False)
    backup_codes = Column(String)
    identity_provider = Column(String)
    identity_provider_id = Column(String)
    inviter_id = Column(Integer)
    plan = Column(String)
    trial_ends_at = Column(DateTime)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    event_types = relationship("EventType", back_populates="user")
    bookings = relationship("Booking", back_populates="user")
    schedules = relationship("Schedule", back_populates="user")


class EventType(Base):
    __tablename__ = "event_types"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_event_type_id = Column(Integer, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    title = Column(String, nullable=False)
    slug = Column(String, index=True)
    description = Column(Text)
    position = Column(Integer, default=0)
    locations = Column(JSON)
    length = Column(Integer, nullable=False)  # in minutes
    hidden = Column(Boolean, default=False)
    before_event_buffer = Column(Integer, default=0)
    after_event_buffer = Column(Integer, default=0)
    team_id = Column(Integer)
    users = Column(JSON)
    recurring_event = Column(JSON)
    disable_guests = Column(Boolean, default=False)
    hide_calendar_notes = Column(Boolean, default=False)
    minimum_booking_notice = Column(Integer, default=120)  # minutes
    require_confirmation = Column(Boolean, default=False)
    disable_confirmation = Column(Boolean, default=False)
    success_redirect_url = Column(String)
    booking_fields = Column(JSON)
    time_slots = Column(JSON)
    metadata = Column(JSON)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="event_types")
    bookings = relationship("Booking", back_populates="event_type")


class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_booking_id = Column(Integer, unique=True, index=True)
    uid = Column(String, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    event_type_id = Column(String, ForeignKey("event_types.id"))
    title = Column(String, nullable=False)
    description = Column(Text)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    attendees = Column(JSON)
    location = Column(String)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    confirmed = Column(Boolean, default=False)
    rejected = Column(Boolean, default=False)
    paid = Column(Boolean, default=False)
    status = Column(String, default="ACCEPTED")  # ACCEPTED, CANCELLED, REJECTED, PENDING
    rescheduled = Column(Boolean, default=False)
    old_booking_id = Column(Integer)
    cancellation_reason = Column(String)
    rejection_reason = Column(String)
    dynamic_event_slug_ref = Column(String)
    dynamic_group_slug_ref = Column(String)
    responses = Column(JSON)
    metadata = Column(JSON)
    is_recorded = Column(Boolean, default=False)
    
    # Relationships
    user = relationship("User", back_populates="bookings")
    event_type = relationship("EventType", back_populates="bookings")


class Schedule(Base):
    __tablename__ = "schedules"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_schedule_id = Column(Integer, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    name = Column(String, nullable=False)
    timezone = Column(String)
    availability = Column(JSON)  # Store availability data as JSON
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="schedules")


class Availability(Base):
    __tablename__ = "availabilities"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_availability_id = Column(Integer, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    event_type_id = Column(String, ForeignKey("event_types.id"))
    days = Column(JSON)  # Array of day numbers (0-6)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    date = Column(DateTime)  # For date overrides
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Team(Base):
    __tablename__ = "teams"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_team_id = Column(Integer, unique=True, index=True)
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, index=True)
    logo = Column(String)
    bio = Column(Text)
    hide_booking_url = Column(Boolean, default=False)
    brand_color = Column(String)
    dark_brand_color = Column(String)
    theme = Column(String)
    time_zone = Column(String)
    time_format = Column(Integer, default=12)
    hide_branding = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Membership(Base):
    __tablename__ = "memberships"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_membership_id = Column(Integer, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    team_id = Column(String, ForeignKey("teams.id"))
    role = Column(String)  # OWNER, ADMIN, MEMBER
    accepted = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_payment_id = Column(Integer, unique=True, index=True)
    booking_id = Column(String, ForeignKey("bookings.id"))
    external_id = Column(String)
    data = Column(JSON)
    fee = Column(Float)
    currency = Column(String)
    success = Column(Boolean, default=False)
    refunded = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Webhook(Base):
    __tablename__ = "webhooks"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    calcom_webhook_id = Column(String, unique=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    team_id = Column(String, ForeignKey("teams.id"))
    subscriber_url = Column(String, nullable=False)
    payload_template = Column(Text)
    active = Column(Boolean, default=True)
    event_triggers = Column(JSON)  # Array of event types
    secret = Column(String)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
