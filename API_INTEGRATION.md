# API Integration Guide

This guide explains how to connect the React frontend to the FastAPI backend.

## Overview

The FastAPI backend provides REST endpoints that the React frontend can consume. All endpoints require authentication via JWT tokens.

## Backend API Base URL

- **Development**: `http://localhost:8000`
- **Production**: Update to your production server URL

## Authentication Flow

### 1. Sign Up
```javascript
const response = await fetch('http://localhost:8000/auth/signup', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'user@example.com',
    username: 'username',
    full_name: 'User Name',
    password: 'securepassword'
  })
});

const user = await response.json();
```

### 2. Login
```javascript
const response = await fetch('http://localhost:8000/auth/login', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'user@example.com',
    password: 'securepassword'
  })
});

const { access_token, user } = await response.json();
localStorage.setItem('token', access_token);
```

### 3. Making Authenticated Requests

Include the token in the Authorization header:

```javascript
const token = localStorage.getItem('token');

const response = await fetch('http://localhost:8000/proposals', {
  method: 'GET',
  headers: {
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json'
  }
});

const proposals = await response.json();
```

## API Endpoints

### Authentication

#### Sign Up
```
POST /auth/signup
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "full_name": "User Name",
  "password": "password"
}

Response: 201 Created
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "full_name": "User Name",
  "is_active": true,
  "created_at": "2026-02-22T10:00:00",
  "updated_at": "2026-02-22T10:00:00"
}
```

#### Login
```
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password"
}

Response: 200 OK
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "user": { ... }
}
```

### Proposals

#### List Proposals
```
GET /proposals?skip=0&limit=10
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Project Proposal",
    "description": "...",
    "type": "RFP",
    "status": "draft",
    "deadline": "2026-03-31T00:00:00",
    "created_at": "2026-02-22T10:00:00",
    "updated_at": "2026-02-22T10:00:00"
  }
]
```

#### Create Proposal
```
POST /proposals
Authorization: Bearer {token}
Content-Type: application/json

{
  "title": "New Proposal",
  "description": "Description here",
  "type": "RFP",
  "status": "draft",
  "deadline": "2026-03-31T00:00:00"
}

Response: 201 Created
{
  "id": 1,
  "user_id": 1,
  "title": "New Proposal",
  "description": "Description here",
  "type": "RFP",
  "status": "draft",
  "deadline": "2026-03-31T00:00:00",
  "created_at": "2026-02-22T10:00:00",
  "updated_at": "2026-02-22T10:00:00"
}
```

#### Get Proposal
```
GET /proposals/{proposal_id}
Authorization: Bearer {token}

Response: 200 OK
{ ... proposal object ... }
```

#### Update Proposal
```
PUT /proposals/{proposal_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "title": "Updated Title",
  "status": "in_progress"
}

Response: 200 OK
{ ... updated proposal object ... }
```

#### Delete Proposal
```
DELETE /proposals/{proposal_id}
Authorization: Bearer {token}

Response: 204 No Content
```

### Answer Library

#### List Answers
```
GET /answers?skip=0&limit=10&category=technical
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Answer Title",
    "content": "Answer content here",
    "category": "technical",
    "tags": "tag1,tag2",
    "created_at": "2026-02-22T10:00:00",
    "updated_at": "2026-02-22T10:00:00"
  }
]
```

#### Create Answer
```
POST /answers
Authorization: Bearer {token}
Content-Type: application/json

{
  "title": "New Answer",
  "content": "Answer content",
  "category": "technical",
  "tags": "tag1,tag2"
}

Response: 201 Created
{ ... answer object ... }
```

#### Update Answer
```
PUT /answers/{answer_id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "content": "Updated content"
}

Response: 200 OK
{ ... updated answer object ... }
```

#### Delete Answer
```
DELETE /answers/{answer_id}
Authorization: Bearer {token}

Response: 204 No Content
```

### Documents

#### List Documents
```
GET /documents?skip=0&limit=10
Authorization: Bearer {token}

Response: 200 OK
[
  {
    "id": 1,
    "user_id": 1,
    "filename": "document.pdf",
    "file_path": "/uploads/document.pdf",
    "file_size": 1024000,
    "mime_type": "application/pdf",
    "description": "Document description",
    "created_at": "2026-02-22T10:00:00",
    "updated_at": "2026-02-22T10:00:00"
  }
]
```

#### Create Document Reference
```
POST /documents
Authorization: Bearer {token}
Content-Type: application/json

{
  "filename": "document.pdf",
  "file_path": "/uploads/document.pdf",
  "file_size": 1024000,
  "mime_type": "application/pdf",
  "description": "Document description"
}

Response: 201 Created
{ ... document object ... }
```

### User Profile

#### Get Profile
```
GET /users/profile
Authorization: Bearer {token}

Response: 200 OK
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "full_name": "User Name",
  "is_active": true,
  "created_at": "2026-02-22T10:00:00",
  "updated_at": "2026-02-22T10:00:00"
}
```

#### Update Profile
```
PUT /users/profile
Authorization: Bearer {token}
Content-Type: application/json

{
  "full_name": "New Name",
  "email": "newemail@example.com",
  "password": "newpassword"
}

Response: 200 OK
{ ... updated user object ... }
```

## Error Responses

All error responses follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created successfully
- `204 No Content` - Request successful, no content to return
- `400 Bad Request` - Invalid request data
- `401 Unauthorized` - Missing or invalid authentication token
- `403 Forbidden` - Authenticated but not authorized for this resource
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Token Management

Store the token in localStorage or a secure cookie:

```javascript
// Store token
localStorage.setItem('token', access_token);

// Retrieve token
const token = localStorage.getItem('token');

// Remove token on logout
localStorage.removeItem('token');
```

## CORS Configuration

The API is configured to accept requests from any origin in development. For production, update the allowed origins in `backend/app/main.py`.

## Rate Limiting

Currently no rate limiting is implemented. Consider adding it for production deployment.

## Pagination

List endpoints support pagination using `skip` and `limit` query parameters:

```javascript
// Get items 10-20
fetch('http://localhost:8000/proposals?skip=10&limit=10')
```

## Filtering

Some endpoints support filtering:

```javascript
// Filter answers by category
fetch('http://localhost:8000/answers?category=technical')
```

## Examples

See the frontend code in `src/integrations/` and `src/hooks/` for practical implementation examples of API integration with React.
