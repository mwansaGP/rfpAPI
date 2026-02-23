# RFP Quick Assist - Full Stack Application

A modern web application for streamlining Request for Proposal (RFP), Request for Information (RFI), and Request for Quote (RFQ) responses.

## Project Structure

```
rfpAPI/
├── backend/                    # FastAPI REST API
│   ├── app/
│   │   ├── main.py            # FastAPI application
│   │   ├── core/              # Configuration & security
│   │   ├── db/                # Database setup
│   │   ├── models/            # SQLAlchemy ORM models
│   │   ├── schemas/           # Pydantic validation schemas
│   │   └── routes/            # API endpoints
│   ├── requirements.txt        # Python dependencies
│   ├── run.py                 # Development server
│   └── README.md              # Backend documentation
├── src/                        # React frontend
│   ├── components/            # Reusable UI components
│   ├── pages/                 # Page-level components
│   ├── contexts/              # React contexts
│   ├── hooks/                 # Custom React hooks
│   ├── integrations/          # External integrations
│   └── lib/                   # Utility functions
├── .env.example               # Environment variables template
├── PROJECT_ARCHITECTURE.md    # Detailed architecture docs
├── README.md                  # This file
└── requirements.txt           # Python dependencies

```

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **PyMySQL** - MySQL database driver
- **Pydantic** - Data validation
- **JWT** - Authentication tokens
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type-safe development
- **Vite** - Build tool
- **TailwindCSS** - Styling
- **shadcn/ui** - Component library
- **React Router** - Client routing
- **TanStack React Query** - Server state management

### Database
- **MySQL** - Relational database

## Getting Started

### Prerequisites

- Python 3.9+
- MySQL 5.7+ or MySQL 8.0+
- Node.js 16+ (for frontend)
- npm or bun

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create Python virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp ../.env.example .env
   # Edit .env with your MySQL credentials
   ```

5. **Run development server**
   ```bash
   python run.py
   ```

   The API will be available at `http://localhost:8000`
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

### Frontend Setup

1. **Navigate to project root**
   ```bash
   cd ..
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   bun install
   ```

3. **Start development server**
   ```bash
   npm run dev
   # or
   bun run dev
   ```

   The frontend will be available at `http://localhost:5173`

## API Documentation

For detailed API documentation, see [Backend README](backend/README.md)

### Key Endpoints

#### Authentication
- `POST /auth/signup` - Register user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user

#### Proposals
- `GET /proposals` - List proposals
- `POST /proposals` - Create proposal
- `GET /proposals/{id}` - Get proposal
- `PUT /proposals/{id}` - Update proposal
- `DELETE /proposals/{id}` - Delete proposal

#### Answer Library
- `GET /answers` - List answers
- `POST /answers` - Create answer
- `GET /answers/{id}` - Get answer
- `PUT /answers/{id}` - Update answer
- `DELETE /answers/{id}` - Delete answer

#### Documents
- `GET /documents` - List documents
- `POST /documents` - Upload document
- `DELETE /documents/{id}` - Delete document

#### Users
- `GET /users/profile` - Get profile
- `PUT /users/profile` - Update profile

## Environment Variables

See `.env.example` for all available configuration options:

```
# Database
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=password
MYSQL_DATABASE=rfp_quick_assist

# API
API_TITLE=RFP Quick Assist API
DEBUG=True

# JWT
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Database Schema

The MySQL database includes the following tables:

- **users** - User accounts and authentication
- **proposals** - RFP/RFI/RFQ documents
- **questions** - Proposal questions and answers
- **answer_library** - Reusable answer templates
- **documents** - Supporting documents

See [Backend README](backend/README.md) for detailed schema information.

## Development Workflow

1. **Start MySQL service**
   ```bash
   # macOS (with Homebrew)
   brew services start mysql

   # Windows (if installed as service)
   net start MySQL80

   # Or run directly
   mysqld
   ```

2. **Start backend API**
   ```bash
   cd backend
   python run.py
   ```

3. **Start frontend development server**
   ```bash
   npm run dev
   ```

4. **Access application**
   - Frontend: `http://localhost:5173`
   - API: `http://localhost:8000`
   - API Docs: `http://localhost:8000/docs`

## Building for Production

### Backend
```bash
cd backend
# Set DEBUG=False in .env
# Update SECRET_KEY to a secure random value
gunicorn -w 4 -b 0.0.0.0:8000 app.main:app
```

### Frontend
```bash
npm run build
# Deploy dist/ folder
```

## Troubleshooting

### Database Connection Issues
- Ensure MySQL is running
- Verify credentials in `.env`
- Check database exists: `mysql -u root -p -e "SHOW DATABASES;"`

### API Port Already in Use
```bash
# Change port in backend/run.py or use:
python -m uvicorn app.main:app --port 8001
```

### Frontend Port Already in Use
```bash
npm run dev -- --port 5174
```

### CORS Errors
- Ensure backend CORS is configured correctly
- In production, update allowed origins in `backend/app/main.py`

## Contributing

1. Create feature branch
2. Make changes
3. Test thoroughly
4. Submit pull request

## License

[Add your license here]

## Support

For issues and questions, please contact the development team.
