# Cal.com API v2 Integration Updates

## 🚀 Overview

This document outlines the comprehensive updates made to the Cal.com FastAPI integration to support the new Cal.com API v2, as documented in the [Cal.com API v2 Reference](https://cal.com/docs/api-reference/v2/introduction).

## 📊 Key Changes Summary

### 1. API Base URL Updated
- **v1**: `https://api.cal.com/v1`
- **v2**: `https://api.cal.com/v2` ✅

### 2. Enhanced Authentication Methods
| Method | Description | Usage |
|--------|-------------|--------|
| **API Key** | Standard user authentication | Personal/Team customers |
| **OAuth Client Credentials** | Platform customer authentication | Managed users, platform webhooks |
| **Managed User Access Token** | Individual user tokens | Managed user operations |

### 3. New Endpoint Categories

#### Platform Endpoints (OAuth Client Credentials Required)
- `POST /platform/managed-users` - Create managed user
- `GET /platform/managed-users` - List managed users
- `PATCH /platform/managed-users/{id}` - Update managed user
- `DELETE /platform/managed-users/{id}` - Delete managed user
- `POST /platform/managed-users/refresh` - Refresh tokens
- `POST /platform/managed-users/{id}/force-refresh` - Force refresh tokens

#### Organization Endpoints (Enhanced Management)
- `GET /orgs/users` - List organization users
- `POST /orgs/users` - Create organization user
- `GET /orgs/bookings` - Organization-wide bookings
- `GET /orgs/teams` - List organization teams
- `POST /orgs/teams` - Create organization team
- `GET /orgs/memberships` - List memberships

#### Slots Endpoints (New Reservation System)
- `GET /slots` - Get available time slots
- `POST /slots` - Reserve a time slot
- `GET /slots/{id}` - Get reserved slot
- `PATCH /slots/{id}` - Update reserved slot
- `DELETE /slots/{id}` - Release reserved slot

## 🔧 Technical Implementation Changes

### 1. Service Layer Updates (`calcom_service.py`)

#### Enhanced Authentication Handler
```python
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
```

#### New Platform Methods
- ✅ `create_managed_user()`
- ✅ `list_managed_users()`
- ✅ `refresh_managed_user_tokens()`
- ✅ `force_refresh_managed_user_tokens()`

#### Enhanced Organization Methods
- ✅ `list_org_users()`
- ✅ `create_org_user()`
- ✅ `get_org_bookings()`
- ✅ `list_org_teams()`
- ✅ `create_org_team()`

#### Advanced Slot Management
- ✅ `get_available_slots()`
- ✅ `reserve_slot()`
- ✅ `update_reserved_slot()`
- ✅ `delete_reserved_slot()`

#### Enhanced Booking Features
- ✅ `get_booking_recordings()`
- ✅ `get_booking_transcripts()`
- ✅ `reschedule_booking()`
- ✅ `reassign_booking_auto()`
- ✅ `confirm_booking()`
- ✅ `decline_booking()`

### 2. Route Updates

#### New Route Files
1. **`platform.py`** - Platform managed user operations
2. **`organizations.py`** - Organization-wide management
3. **`slots.py`** - Advanced slot reservation system

#### Enhanced Existing Routes
- Updated to support new v2 endpoint structure
- Added documentation endpoints for each category
- Enhanced error handling and logging

### 3. Configuration Updates (`config.py`)

#### New Environment Variables
```python
# Cal.com OAuth (for Platform customers)
calcom_client_id: Optional[str] = Field(default=None, env="CALCOM_CLIENT_ID")
calcom_client_secret: Optional[str] = Field(default=None, env="CALCOM_CLIENT_SECRET")

# Cal.com Environment
calcom_environment: str = Field(default="test", env="CALCOM_ENVIRONMENT")
```

## 🎯 New Capabilities

### 1. Platform Customer Features
- **Managed Users**: Create and manage users programmatically
- **Token Management**: Refresh and force refresh user tokens
- **Multi-tenant Support**: Platform-level user management

### 2. Organization Features
- **Organization-wide Booking Access**: View all bookings across the organization
- **Enhanced Team Management**: Create and manage teams at organization level
- **User Management**: Manage organization users with enhanced permissions

### 3. Advanced Slot Management
- **Real-time Availability**: Check available slots for event types
- **Slot Reservations**: Temporarily reserve slots for booking flows
- **Reservation Management**: Update and release reserved slots

### 4. Enhanced Booking Lifecycle
- **Recording Access**: Get booking recordings
- **Transcript Downloads**: Access meeting transcripts
- **Advanced Reassignment**: Auto and manual booking reassignment
- **Booking Confirmation**: Confirm/decline booking requests

### 5. Conferencing & Calendar Integration
- **App Management**: Connect and manage conferencing applications
- **Default Settings**: Set default conferencing apps
- **Calendar Integration**: Enhanced calendar connection management

## 📚 API Endpoint Mapping

### Platform Endpoints
| v2 Endpoint | Method | Description | Auth Required |
|-------------|--------|-------------|---------------|
| `/platform/managed-users` | POST | Create managed user | OAuth Client |
| `/platform/managed-users` | GET | List managed users | OAuth Client |
| `/platform/managed-users/{id}` | GET/PATCH/DELETE | CRUD operations | OAuth Client |
| `/platform/managed-users/refresh` | POST | Refresh tokens | OAuth Client |

### Organization Endpoints
| v2 Endpoint | Method | Description | Auth Required |
|-------------|--------|-------------|---------------|
| `/orgs/users` | GET/POST | User management | API Key |
| `/orgs/bookings` | GET | Organization bookings | API Key |
| `/orgs/teams` | GET/POST | Team management | API Key |
| `/orgs/memberships` | GET/POST | Membership management | API Key |

### Enhanced Booking Endpoints
| v2 Endpoint | Method | Description | Auth Required |
|-------------|--------|-------------|---------------|
| `/bookings/{id}/recordings` | GET | Get recordings | API Key |
| `/bookings/{id}/transcripts` | GET | Get transcripts | API Key |
| `/bookings/{id}/reschedule` | POST | Reschedule booking | API Key |
| `/bookings/{id}/reassign/auto` | POST | Auto reassignment | API Key |
| `/bookings/{id}/confirm` | POST | Confirm booking | API Key |

## 🔐 Authentication Flows

### 1. Platform Customer Flow
```
1. Get OAuth client credentials from platform dashboard
2. Use x-cal-client-id and x-cal-secret-key headers
3. Create managed users
4. Get managed user access tokens
5. Use managed user tokens for individual operations
```

### 2. Organization Customer Flow
```
1. Use standard API key authentication
2. Access organization-wide endpoints
3. Manage teams and users at organization level
```

### 3. Standard Customer Flow
```
1. Use personal API key
2. Access individual user endpoints
3. Standard CRUD operations
```

## 📈 Advantages Over v1

### Enhanced Functionality
- ✅ **Platform API**: Managed user functionality
- ✅ **Organization Management**: Enhanced team and user management
- ✅ **Slot Reservations**: Advanced booking flow support
- ✅ **Enhanced Bookings**: Recordings, transcripts, reassignment
- ✅ **Multi-auth**: Three authentication methods

### Improved Developer Experience
- ✅ **Better Documentation**: Comprehensive endpoint documentation
- ✅ **Structured Endpoints**: Logical grouping by customer type
- ✅ **Enhanced Error Handling**: Better error responses
- ✅ **Real-time Features**: Live availability checking

## 🚀 Migration Benefits

### For SaaS Platforms
- Create and manage customer users programmatically
- White-label scheduling solutions
- Multi-tenant architecture support

### For Enterprise
- Organization-wide visibility and control
- Enhanced team management
- Advanced booking workflows

### For Developers
- Better API structure and documentation
- Multiple authentication options
- Advanced booking features

## 📝 Usage Examples

### Creating a Managed User (Platform)
```python
# Platform customer creating managed user
user_data = {
    "email": "user@example.com",
    "name": "John Doe",
    "timeZone": "America/New_York"
}
response = await calcom_service.create_managed_user(user_data)
access_token = response["data"]["accessToken"]
```

### Reserving a Slot
```python
# Reserve a slot for custom booking flow
slot_data = {
    "eventTypeId": "123",
    "slotTime": "2024-12-01T10:00:00Z",
    "duration": 30,
    "timeZone": "America/New_York"
}
reserved_slot = await calcom_service.reserve_slot(slot_data)
```

### Organization Booking Management
```python
# Get all organization bookings
org_bookings = await calcom_service.get_org_bookings(take=100)

# Get specific user's bookings
user_bookings = await calcom_service.get_org_user_bookings("user-123")
```

## 🎯 Conclusion

The Cal.com API v2 integration provides significantly enhanced capabilities compared to v1, with platform-level user management, advanced slot reservations, enhanced booking features, and better organization management. This positions Cal.com as an even stronger alternative to Calendly for enterprise and platform customers.

The integration now supports all major v2 features while maintaining backward compatibility patterns where possible, making it a comprehensive solution for scheduling platform integrations.
