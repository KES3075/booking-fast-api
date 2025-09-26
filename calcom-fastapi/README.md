# Cal.com FastAPI Integration - API v2

A comprehensive FastAPI application that integrates with Cal.com's API v2 and stores data in a PostgreSQL database. This application provides a complete wrapper around Cal.com's latest API v2 with enhanced platform features, organization management, and advanced booking capabilities.

## 🚀 Features

### Cal.com API v2 Integration
- **Platform API**: Managed user functionality for SaaS platforms
- **Organization Management**: Enhanced team and user management
- **Advanced Slot System**: Real-time slot reservations and management
- **Enhanced Bookings**: Recordings, transcripts, reassignment capabilities
- **Multiple Authentication**: API key, OAuth client, managed user tokens
- **Complete CRUD Operations**: Full control over all Cal.com resources

### Application Features
- **PostgreSQL Database**: Async SQLAlchemy with Neon DB support
- **Type Safety**: Full Pydantic schema validation with v2 API support
- **Advanced Webhook Support**: Handle enhanced Cal.com v2 webhook events
- **Comprehensive Models**: Database models for all Cal.com v2 entities
- **Structured Logging**: JSON structured logging with request tracking
- **API Documentation**: Interactive docs with v2 endpoint coverage

## 📊 Cal.com vs Calendly API Comparison

| Feature | Cal.com | Calendly |
|---------|---------|----------|
| Create Event Types | ✅ Full API support | ❌ Web interface only |
| CRUD Operations | ✅ Complete | ❌ Mostly read-only |
| Team Management | ✅ Full API support | ❌ Limited |
| Custom Fields | ✅ Supported | ❌ Limited |
| Webhooks | ✅ Full support | ✅ Supported |
| Open Source | ✅ Yes | ❌ Proprietary |
| Pricing | ✅ Self-hosted option | ❌ SaaS only |

## 📋 Prerequisites

- Python 3.8+
- PostgreSQL database (Neon DB recommended)
- Cal.com account with API access
- API Key from Cal.com

## 🛠️ Installation

### 1. Clone and Setup

```bash
cd /path/to/books
cd calcom-fastapi
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Copy the example environment file and configure it:

```bash
cp env.example .env
```

Edit `.env` with your configuration:

```env
# Database Configuration
DATABASE_URL=postgresql+asyncpg://username:password@your-neon-hostname.neon.tech/dbname
DATABASE_URL_SYNC=postgresql://username:password@your-neon-hostname.neon.tech/dbname

# Cal.com API Configuration
CALCOM_API_KEY=your_calcom_api_key_here
CALCOM_API_BASE_URL=https://api.cal.com/v1
CALCOM_APP_URL=https://app.cal.com

# Application Configuration
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
ENVIRONMENT=development
DEBUG=True

# Logging
LOG_LEVEL=INFO
```

## 🔑 Cal.com API Setup

### 1. Get API Key

1. Log into your Cal.com account at https://app.cal.com
2. Go to Settings → Security
3. Generate a new API key
4. Add the API key to your `.env` file

### 2. Test API Access

```bash
curl -H "Authorization: Bearer YOUR_API_KEY" https://api.cal.com/v1/me
```

## 🚀 Running the Application

### Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

## 📖 API Documentation

Once the application is running, you can access:

- **Application**: http://localhost:8001
- **Swagger UI**: http://localhost:8001/docs
- **ReDoc**: http://localhost:8001/redoc
- **API Comparison**: http://localhost:8001/api-comparison

## 🔗 API Endpoints

### Users
- `GET /api/v1/users/me` - Get current user information
- `GET /api/v1/users/` - List users with pagination
- `GET /api/v1/users/{id}` - Get user by ID
- `POST /api/v1/users/` - Create new user
- `PATCH /api/v1/users/{id}` - Update user
- `DELETE /api/v1/users/{id}` - Delete user

### Event Types
- `GET /api/v1/event-types/docs` - Get documentation about event types
- `GET /api/v1/event-types/` - List event types
- `GET /api/v1/event-types/{id}` - Get event type by ID
- `POST /api/v1/event-types/` - **Create new event type** ⭐
- `PATCH /api/v1/event-types/{id}` - **Update event type** ⭐
- `DELETE /api/v1/event-types/{id}` - **Delete event type** ⭐

### Bookings
- `GET /api/v1/bookings/` - List bookings with filters
- `GET /api/v1/bookings/{id}` - Get booking by ID
- `POST /api/v1/bookings/` - Create new booking
- `PATCH /api/v1/bookings/{id}` - Update booking
- `PATCH /api/v1/bookings/{id}/cancel` - Cancel booking
- `DELETE /api/v1/bookings/{id}` - Delete booking

### Schedules
- `GET /api/v1/schedules/` - List schedules
- `GET /api/v1/schedules/{id}` - Get schedule by ID
- `POST /api/v1/schedules/` - Create new schedule
- `PATCH /api/v1/schedules/{id}` - Update schedule
- `DELETE /api/v1/schedules/{id}` - Delete schedule

### Availability
- `GET /api/v1/availability/` - List availabilities
- `GET /api/v1/availability/{id}` - Get availability by ID
- `POST /api/v1/availability/` - Create availability
- `PATCH /api/v1/availability/{id}` - Update availability
- `DELETE /api/v1/availability/{id}` - Delete availability
- `GET /api/v1/availability/slots/busy` - Get busy times
- `GET /api/v1/availability/slots/available` - Get available slots

### Teams
- `GET /api/v1/teams/` - List teams
- `GET /api/v1/teams/{id}` - Get team by ID
- `POST /api/v1/teams/` - Create new team
- `PATCH /api/v1/teams/{id}` - Update team
- `DELETE /api/v1/teams/{id}` - Delete team
- `GET /api/v1/teams/{id}/memberships` - List team memberships
- `POST /api/v1/teams/{id}/memberships` - Create team membership

### Webhooks
- `GET /api/v1/webhooks/` - List webhooks
- `GET /api/v1/webhooks/{id}` - Get webhook by ID
- `POST /api/v1/webhooks/` - Create webhook
- `PATCH /api/v1/webhooks/{id}` - Update webhook
- `DELETE /api/v1/webhooks/{id}` - Delete webhook
- `POST /api/v1/webhooks/webhook-handler` - Handle incoming webhooks

## 📁 Project Structure

```
calcom-fastapi/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── api/
│   │   ├── __init__.py
│   │   ├── api.py              # API router
│   │   └── routes/             # API route modules
│   │       ├── users.py
│   │       ├── event_types.py
│   │       ├── bookings.py
│   │       ├── schedules.py
│   │       ├── availability.py
│   │       ├── teams.py
│   │       └── webhooks.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py           # Application configuration
│   │   └── logging.py          # Logging configuration
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py             # Database base class
│   │   ├── models.py           # SQLAlchemy models
│   │   └── session.py          # Database session management
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── base.py             # Base Pydantic schemas
│   │   └── calcom.py           # Cal.com specific schemas
│   └── services/
│       ├── __init__.py
│       └── calcom_service.py   # Cal.com API service
├── migrations/                 # Alembic migrations
├── tests/                      # Test files
├── requirements.txt            # Python dependencies
├── env.example                 # Environment variables example
└── README.md                   # This file
```

## 🔧 Key Differences from Calendly Integration

### 1. Event Type Management
```python
# Cal.com - You CAN create event types via API ✅
POST /api/v1/event-types/
{
    "title": "30 min meeting",
    "slug": "30min",
    "length": 30,
    "description": "Quick meeting",
    "locations": [{"type": "integrations:zoom"}]
}

# Calendly - Must use web interface ❌
```

### 2. Full CRUD Operations
```python
# Cal.com supports full CRUD on all resources
GET    /api/v1/bookings/      # Read
POST   /api/v1/bookings/      # Create  
PATCH  /api/v1/bookings/{id}  # Update
DELETE /api/v1/bookings/{id}  # Delete

# Calendly is mostly read-only
GET    /api/v1/scheduled-events/     # Read only
DELETE /api/v1/scheduled-events/{id} # Cancel only
```

### 3. Team Management
```python
# Cal.com - Full team management
POST /api/v1/teams/
POST /api/v1/teams/{id}/memberships

# Calendly - Limited team operations
GET /api/v1/organizations/  # Read only
```

## 🧪 Testing

### Basic Test
```bash
# Test the application is running
curl http://localhost:8001/health

# Test API comparison endpoint
curl http://localhost:8001/api-comparison
```

### API Tests
```bash
# Get current user (requires valid API key)
curl -H "Authorization: Bearer YOUR_API_KEY" \
     http://localhost:8001/api/v1/users/me

# List event types
curl -H "Authorization: Bearer YOUR_API_KEY" \
     http://localhost:8001/api/v1/event-types/
```

## 🔒 Security

- Use environment variables for all sensitive configuration
- Implement proper authentication and authorization for production
- Use HTTPS in production
- Validate and sanitize all input data
- Secure your Cal.com API keys

## 🔗 Webhook Events

Cal.com supports the following webhook events:

- `BOOKING_CREATED` - New booking created
- `BOOKING_CANCELLED` - Booking cancelled
- `BOOKING_RESCHEDULED` - Booking rescheduled
- `BOOKING_PAID` - Payment completed
- `MEETING_ENDED` - Meeting ended

## 📚 References

- [Cal.com API Documentation](https://docs.cal.com/docs/enterprise-features/api)
- [Cal.com GitHub Repository](https://github.com/calcom/cal.com)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org)
- [Neon Documentation](https://neon.tech/docs)

## 🎯 Use Cases

### 1. Event Management Platform
Build a comprehensive event management system with full control over event types, schedules, and bookings.

### 2. Team Collaboration Tool
Manage team schedules, availability, and shared event types across your organization.

### 3. Custom Booking Flow
Create custom booking experiences with your own UI while leveraging Cal.com's scheduling engine.

### 4. Analytics and Reporting
Track booking patterns, user behavior, and generate custom reports from Cal.com data.

### 5. Integration Platform
Connect Cal.com with other tools in your workflow using webhooks and API integrations.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Run tests and linting
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

---

**Note**: This Cal.com integration provides significantly more capabilities than the Calendly integration due to Cal.com's comprehensive API that supports full CRUD operations on all resources.
