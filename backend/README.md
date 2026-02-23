# Backend FastAPI Application

This directory contains the FastAPI REST API backend for the RFP Quick Assist application.

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── core/
│   │   ├── config.py          # Configuration management
│   │   ├── security.py        # JWT and password utilities
│   │   └── __init__.py
│   ├── db/
│   │   ├── database.py        # Database connection and session management
│   │   ├── init_db.py         # Database initialization
│   │   └── __init__.py
│   ├── models/
│   │   ├── models.py          # SQLAlchemy ORM models
│   │   └── __init__.py
│   ├── schemas/
│   │   ├── schemas.py         # Pydantic request/response schemas
│   │   └── __init__.py
│   └── routes/
│       ├── auth.py            # Authentication endpoints
│       ├── users.py           # User profile endpoints
│       ├── proposals.py        # Proposal CRUD endpoints
│       ├── answers.py         # Answer library endpoints
│       ├── documents.py       # Document management endpoints
│       └── __init__.py
├── run.py                      # Development server runner
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and update with your MySQL credentials:

```bash
cp ../.env.example .env
```

Edit `.env` with your database details:
```
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=rfp_quick_assist
SECRET_KEY=your-secret-key-here
```

### 3. Initialize Database

The database tables are automatically created when the server starts. If you need to manually initialize:

```bash
python -m app.db.init_db
```

### 4. Run Development Server

```bash
python run.py
```

The API will be available at `http://localhost:8000`

### 5. Access API Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Authentication (`/auth`)
- `POST /auth/signup` - Register new user
- `POST /auth/login` - Login and get access token
- `GET /auth/me` - Get current authenticated user

### Users (`/users`)
- `GET /users/profile` - Get current user profile
- `PUT /users/profile` - Update user profile
- `GET /users/{user_id}` - Get user public info

### Proposals (`/proposals`)
- `GET /proposals` - List all user proposals
- `POST /proposals` - Create new proposal
- `GET /proposals/{proposal_id}` - Get proposal details
- `PUT /proposals/{proposal_id}` - Update proposal
- `DELETE /proposals/{proposal_id}` - Delete proposal

### Answer Library (`/answers`)
- `GET /answers` - List all answers
- `POST /answers` - Create new answer
- `GET /answers/{answer_id}` - Get answer details
- `PUT /answers/{answer_id}` - Update answer
- `DELETE /answers/{answer_id}` - Delete answer

### Documents (`/documents`)
- `GET /documents` - List all documents
- `POST /documents` - Create document reference
- `GET /documents/{document_id}` - Get document details
- `PUT /documents/{document_id}` - Update document
- `DELETE /documents/{document_id}` - Delete document

## Database Schema

### Users Table
- id (PK)
- email (unique)
- username (unique)
- full_name
- hashed_password
- is_active
- created_at
- updated_at

### Proposals Table
- id (PK)
- user_id (FK)
- title
- description
- type (RFP, RFI, RFQ)
- status (draft, in_progress, submitted, completed)
- deadline
- created_at
- updated_at

### Questions Table
- id (PK)
- proposal_id (FK)
- question_text
- answer_text
- order
- created_at
- updated_at

### Answer Library Table
- id (PK)
- user_id (FK)
- title
- content
- category
- tags
- created_at
- updated_at

### Documents Table
- id (PK)
- user_id (FK)
- filename
- file_path
- file_size
- mime_type
- description
- created_at
- updated_at

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. 

### How to use:
1. Register or login via `/auth/signup` or `/auth/login`
2. Include the token in the `Authorization` header: `Authorization: Bearer <token>`
3. Token expires after the configured `ACCESS_TOKEN_EXPIRE_MINUTES` (default: 30)

## Development Notes

- The API automatically creates database tables on startup
- CORS is enabled for all origins (update for production)
- Password hashing uses bcrypt with passlib
- Database uses UTF-8MB4 charset for full Unicode support
- All timestamps are in UTC

## Production Deployment

Before deploying to production:

1. Update `SECRET_KEY` in `.env` to a secure random value
2. Set `DEBUG=False` in `.env`
3. Configure specific origins in CORS middleware
4. Use environment variables for sensitive data
5. Set up proper database backups
6. Consider using a production ASGI server (Gunicorn, etc.)

## Troubleshooting

### Database connection error
- Ensure MySQL is running
- Verify credentials in `.env`
- Check that the database name exists

### JWT token errors
- Ensure token is included in request headers
- Check that token hasn't expired
- Verify `SECRET_KEY` is consistent

### 404 errors on protected endpoints
- Make sure to include the `Authorization` header
- Verify the resource belongs to the current user

## License

Part of the RFP Quick Assist project
