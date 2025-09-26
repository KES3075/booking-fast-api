# Calendly FastAPI Integration

A comprehensive FastAPI application that integrates with Calendly's API and stores data in a PostgreSQL database hosted on Neon.

## 🚀 Features

- **Complete Calendly API Integration**: All major Calendly endpoints covered
- **PostgreSQL Database**: Async SQLAlchemy with Neon DB support
- **Comprehensive Models**: Database models for all Calendly entities
- **Type Safety**: Full Pydantic schema validation
- **Structured Logging**: JSON structured logging with request tracking
- **Database Migrations**: Alembic for database schema management
- **Error Handling**: Comprehensive error handling and logging
- **API Documentation**: Automatic OpenAPI/Swagger documentation
- **Webhook Support**: Handle Calendly webhooks

## 📋 Prerequisites

- Python 3.8+
- PostgreSQL database (Neon DB recommended)
- Calendly account with API access
- Personal Access Token from Calendly

## 🛠️ Installation

### 1. Clone and Setup

```bash
git clone <your-repo>
cd calendly-fastapi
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

# Calendly API Configuration
CALENDLY_API_TOKEN=your_calendly_personal_access_token
CALENDLY_API_BASE_URL=https://api.calendly.com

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

## 🗄️ Database Setup

### 1. Set up Neon Database

1. Create an account at [Neon](https://neon.tech)
2. Create a new database
3. Copy the connection string to your `.env` file

### 2. Initialize Migrations

```bash
alembic init migrations
```

### 3. Create Initial Migration

```bash
alembic revision --autogenerate -m "Initial migration"
```

### 4. Run Migrations

```bash
alembic upgrade head
```

## 🔑 Calendly API Setup

### 1. Get Personal Access Token

1. Go to [Calendly Developer Portal](https://developer.calendly.com)
2. Create a new application or use existing one
3. Generate a Personal Access Token
4. Add the token to your `.env` file

### 2. Test API Access

```bash
curl -H "Authorization: Bearer YOUR_TOKEN" https://api.calendly.com/users/me
```

## 🚀 Running the Application

### Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 📖 API Documentation

Once the application is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 🔗 API Endpoints

### Users
- `GET /api/v1/users/me` - Get current user information
- `GET /api/v1/users/{user_uri}` - Get user by URI

### Event Types
- `GET /api/v1/event-types/` - List event types
- `GET /api/v1/event-types/{uuid}` - Get event type by UUID
- `GET /api/v1/event-types/{uuid}/available_times` - Get available times

### Scheduled Events
- `GET /api/v1/scheduled-events/` - List scheduled events
- `GET /api/v1/scheduled-events/{uuid}` - Get scheduled event by UUID
- `DELETE /api/v1/scheduled-events/{uuid}` - Cancel scheduled event
- `GET /api/v1/scheduled-events/{uuid}/invitees` - List event invitees

### Invitees
- `GET /api/v1/invitees/{uuid}` - Get invitee by UUID
- `POST /api/v1/invitees/{uuid}/no_show` - Mark invitee as no-show
- `DELETE /api/v1/invitees/{uuid}/no_show` - Remove no-show mark

### Organizations
- `GET /api/v1/organizations/` - List organizations
- `GET /api/v1/organizations/{uuid}` - Get organization by UUID
- `GET /api/v1/organizations/{uuid}/memberships` - List memberships
- `GET /api/v1/organizations/memberships/{uuid}` - Get membership by UUID

### Webhooks
- `POST /api/v1/webhooks/` - Create webhook subscription
- `GET /api/v1/webhooks/` - List webhook subscriptions
- `GET /api/v1/webhooks/{uuid}` - Get webhook by UUID
- `DELETE /api/v1/webhooks/{uuid}` - Delete webhook subscription
- `POST /api/v1/webhooks/webhook-handler` - Handle incoming webhooks

### Routing Forms
- `GET /api/v1/routing-forms/` - List routing forms
- `GET /api/v1/routing-forms/{uuid}` - Get routing form by UUID
- `GET /api/v1/routing-forms/{uuid}/submissions` - List form submissions
- `GET /api/v1/routing-forms/submissions/{uuid}` - Get submission by UUID

## 📁 Project Structure

```
calendly-fastapi/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── api/
│   │   ├── __init__.py
│   │   ├── api.py              # API router
│   │   └── routes/             # API route modules
│   │       ├── users.py
│   │       ├── event_types.py
│   │       ├── scheduled_events.py
│   │       ├── invitees.py
│   │       ├── organizations.py
│   │       ├── webhooks.py
│   │       └── routing_forms.py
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
│   │   └── calendly.py         # Calendly-specific schemas
│   └── services/
│       ├── __init__.py
│       └── calendly_service.py # Calendly API service
├── migrations/                 # Alembic migrations
├── tests/                      # Test files
├── requirements.txt            # Python dependencies
├── alembic.ini                # Alembic configuration
├── env.example                # Environment variables example
└── README.md                  # This file
```

## 🧪 Testing

### Run Tests

```bash
pytest
```

### Test Coverage

```bash
pytest --cov=app tests/
```

## 🔧 Development

### Adding New Endpoints

1. Create or update the service method in `app/services/calendly_service.py`
2. Add the route in the appropriate file in `app/api/routes/`
3. Update schemas in `app/schemas/calendly.py` if needed
4. Update database models in `app/db/models.py` if needed
5. Create and run migrations if database changes are made

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## 🔒 Security

- Never commit your `.env` file
- Use environment variables for all sensitive configuration
- Implement proper authentication and authorization for production
- Use HTTPS in production
- Validate and sanitize all input data

## 📊 Monitoring

The application includes structured logging with request tracking. Logs are in JSON format for easy parsing by log aggregation systems.

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify your Neon DB connection string
   - Check if the database exists and is accessible

2. **Calendly API Authentication Error**
   - Verify your Personal Access Token
   - Check token permissions and expiry

3. **Import Errors**
   - Ensure all dependencies are installed
   - Check Python path configuration

### Debugging

Enable debug mode in your `.env`:
```env
DEBUG=True
LOG_LEVEL=DEBUG
```

## 📚 References

- [Calendly API Documentation](https://calendly.com/integrations/api/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org)
- [Alembic Documentation](https://alembic.sqlalchemy.org)
- [Neon Documentation](https://neon.tech/docs)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Run tests and linting
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License.
