# Pydantic Integration for Cal.com FastAPI

## Overview

The Cal.com FastAPI integration has been completely updated to use Pydantic models for all API calls, providing enhanced type safety, validation, and developer experience.

## Key Benefits

### 1. Type Safety
- All API inputs and outputs are now strongly typed
- IDE autocomplete and error detection
- Runtime validation of data structures
- Automatic conversion between Python types and JSON

### 2. Enhanced Validation
- Automatic validation of email addresses using `EmailStr`
- Field validation with constraints (e.g., `gt=0` for positive numbers)
- Required vs optional field validation
- Enum validation for status fields and roles

### 3. Better Developer Experience
- Clear, documented schemas for all endpoints
- Automatic API documentation with examples
- Easy to understand data structures
- Consistent naming conventions

## Schema Structure

### Platform API Schemas
```python
# Managed Users (Platform customers)
ManagedUserCreate
ManagedUserUpdate  
ManagedUserResponse
TokenRefreshRequest
TokenRefreshResponse
```

### Organization API Schemas
```python
# Organization management
OrganizationUserCreate
OrganizationUserUpdate
OrganizationTeamCreate
OrganizationTeamUpdate
OrganizationMembershipCreate
OrganizationMembershipUpdate
```

### Event Type Schemas
```python
# Event types with enhanced v2 features
EventTypeCreateV2
EventTypeUpdateV2
EventTypeLocation
EventTypeBookingField
```

### Booking Schemas
```python
# Enhanced booking capabilities
BookingCreateV2
BookingUpdateV2
BookingRescheduleRequest
BookingReassignRequest
BookingDeclineRequest
BookingAttendee
```

### Schedule & Availability Schemas
```python
# Schedule management
ScheduleCreateV2
ScheduleUpdateV2
ScheduleAvailability
```

### Slot Management Schemas
```python
# Advanced slot reservation system
SlotAvailabilityRequest
SlotReservationRequest
SlotReservationUpdate
```

### Webhook Schemas
```python
# Enhanced webhook system
WebhookCreateV2
WebhookUpdateV2
```

### Team Management Schemas
```python
# Team and membership management
TeamCreateV2
TeamUpdateV2
TeamMembershipCreateV2
TeamMembershipUpdateV2
```

### Integration Schemas
```python
# Conferencing and calendar integration
ConferencingAppConnect
ConferencingAppDefault
CalendarConnect
CalendarBusyTimeRequest
```

### Legacy Support Schemas
```python
# Backward compatibility
UserCreate
UserUpdate
```

## Enums for Type Safety

```python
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
```

## Service Layer Updates

### Automatic Pydantic Conversion
The `CalcomService._make_request` method now automatically converts Pydantic models to dictionaries:

```python
async def _make_request(
    self, 
    method: str, 
    endpoint: str, 
    params: Optional[Dict[str, Any]] = None,
    json_data: Optional[Union[Dict[str, Any], BaseModel]] = None,
    auth_type: str = "api_key",
    access_token: Optional[str] = None
) -> Dict[str, Any]:
    # Convert Pydantic model to dict if needed
    if isinstance(json_data, BaseModel):
        json_data = json_data.model_dump(exclude_unset=True)
    
    # Rest of the method...
```

### Method Updates
All service methods have been updated to accept Pydantic models:

```python
# Before
async def create_managed_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:

# After
async def create_managed_user(self, user_data: ManagedUserCreate) -> Dict[str, Any]:
```

## API Route Updates

### Platform Routes Example
```python
@router.post("/managed-users", response_model=Dict[str, Any])
async def create_managed_user(
    user_data: ManagedUserCreate,  # Now uses Pydantic model
    db: AsyncSession = Depends(get_async_db)
):
    """Create a managed user (Platform customers only)"""
    try:
        response = await calcom_service.create_managed_user(user_data)
        return response
    except Exception as e:
        logger.error(f"Error creating managed user: {e}")
        raise HTTPException(status_code=500, detail=str(e))
```

### Booking Routes Example
```python
@router.post("/", response_model=Dict[str, Any])
async def create_booking(
    booking_data: BookingCreateV2,  # Enhanced v2 schema
    db: AsyncSession = Depends(get_async_db)
):
    """Create a new booking"""
    try:
        response = await calcom_service.create_booking(booking_data)
        return response
    except Exception as e:
        logger.error(f"Error creating booking: {e}")
        raise HTTPException(status_code=500, detail=str(e))
```

## Validation Features

### Field Validation Examples
```python
class BookingCreateV2(BaseModel):
    event_type_id: int
    start: datetime = Field(..., description="Start time in ISO 8601 format")
    responses: Dict[str, Any] = Field(default_factory=dict, description="Booking form responses")
    time_zone: str
    language: Optional[str] = "en"
    attendees: Optional[List[BookingAttendee]] = []
    guests: Optional[List[EmailStr]] = []  # Automatic email validation
```

### Enum Validation
```python
class OrganizationUserCreate(BaseModel):
    email: EmailStr
    name: str
    role: Optional[MembershipRole] = MembershipRole.MEMBER  # Enum validation
```

### Numeric Constraints
```python
class EventTypeCreateV2(BaseModel):
    length: int = Field(..., gt=0, description="Duration in minutes")
    minimum_booking_notice: Optional[int] = Field(default=120, description="Minutes before booking")
```

## Error Handling

Pydantic provides automatic validation errors with detailed messages:

```python
# If invalid data is provided, Pydantic will return detailed validation errors
{
    "detail": [
        {
            "loc": ["body", "email"],
            "msg": "field required",
            "type": "value_error.missing"
        },
        {
            "loc": ["body", "length"],
            "msg": "ensure this value is greater than 0",
            "type": "value_error.number.not_gt",
            "ctx": {"limit_value": 0}
        }
    ]
}
```

## Dependencies

Added required dependency for email validation:
```
email-validator==2.1.0
```

## Backward Compatibility

- Legacy schemas are maintained as aliases for backward compatibility
- Existing API endpoints continue to work
- Gradual migration path for existing implementations

## Usage Examples

### Creating a Managed User
```python
user_data = ManagedUserCreate(
    email="user@example.com",
    name="John Doe",
    username="johndoe",
    time_zone="America/New_York",
    time_format=24
)

result = await calcom_service.create_managed_user(user_data)
```

### Creating a Booking
```python
booking_data = BookingCreateV2(
    event_type_id=123,
    start=datetime.now() + timedelta(days=1),
    time_zone="UTC",
    attendees=[
        BookingAttendee(
            name="Jane Smith",
            email="jane@example.com",
            time_zone="America/New_York"
        )
    ]
)

result = await calcom_service.create_booking(booking_data)
```

### Creating an Event Type
```python
event_type_data = EventTypeCreateV2(
    title="30 Minute Meeting",
    slug="30min-meeting",
    length=30,
    description="A quick 30-minute meeting",
    locations=[
        EventTypeLocation(
            type="zoom",
            display_location_publicly=True
        )
    ],
    booking_fields=[
        EventTypeBookingField(
            name="company",
            type="text",
            label="Company Name",
            required=True
        )
    ]
)

result = await calcom_service.create_event_type(event_type_data)
```

## Benefits Summary

1. **Type Safety**: Catch errors at development time
2. **Validation**: Automatic validation of all inputs
3. **Documentation**: Self-documenting API with clear schemas
4. **IDE Support**: Better autocomplete and error detection
5. **Maintainability**: Easier to understand and modify
6. **API Documentation**: Automatic OpenAPI schema generation
7. **Error Messages**: Clear, helpful validation error messages
8. **Future-Proof**: Easy to extend and modify schemas as API evolves

The Pydantic integration significantly improves the robustness, maintainability, and developer experience of the Cal.com FastAPI integration while maintaining full compatibility with Cal.com API v2.
