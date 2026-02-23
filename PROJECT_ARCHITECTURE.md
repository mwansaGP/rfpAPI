# RFP Quick Assist - Project Documentation

## Project Overview

**RFP Quick Assist** is a modern web application designed to streamline the process of responding to Request for Proposal (RFP), Request for Information (RFI), and Request for Quote (RFQ) documents. The platform helps professionals quickly create, manage, and organize proposal responses using a combination of pre-built answer libraries, document management tools, and an intuitive user interface.

### Key Features
- **Proposal Management**: Create and manage multiple RFP, RFI, and RFQ responses
- **Answer Library**: Build and maintain a reusable library of pre-written answers to common questions
- **Document Handling**: Upload, store, and manage supporting documents
- **Dashboard**: Central hub for tracking proposals, pending items, and recent activity
- **PDF Viewer**: Integrated proposal PDF viewer for reference
- **Resource Center**: Access to help documentation and resources
- **Authentication**: Secure user authentication and session management

---

## Technology Stack

### Frontend Framework & Build Tools
- **React 18** - UI component library
- **TypeScript** - Type-safe JavaScript
- **Vite** - Fast build tool and development server
- **React Router** - Client-side routing
- **TailwindCSS** - Utility-first CSS framework
- **PostCSS** - CSS transformation tool

### UI Component Library
- **shadcn/ui** - Reusable component library built on Radix UI
- **Radix UI** - Low-level, unstyled, accessible component primitives
- **Lucide React** - Icon library

### State Management & Data Fetching
- **TanStack React Query** - Server state management and data fetching
- **React Context API** - Application-level state (authentication)
- **React Hook Form** - Form state management
- **Hookform Resolvers** - Validation with form libraries

### Backend & Database
- **Supabase** - Backend-as-a-Service (PostgreSQL database + auth)
- **Supabase Auth** - Authentication and user management
- **Supabase JavaScript Client** - Supabase API client

### Testing & Linting
- **Vitest** - Unit testing framework
- **ESLint** - Code linting and quality assurance
- **@typescript-eslint** - TypeScript linting rules

### Development Environment
- **Bun** - JavaScript runtime and package manager
- **Lovable** - AI-assisted development platform (integrated via component tagger)

---

## Project Structure

```
rfp-quick-assist/
├── src/
│   ├── App.tsx                    # Main application component with routing
│   ├── main.tsx                   # Application entry point
│   ├── index.css                  # Global styles
│   ├── App.css                    # App-specific styles
│   ├── vite-env.d.ts              # Vite environment type definitions
│   │
│   ├── components/                # Reusable UI components
│   │   ├── NavLink.tsx            # Navigation link component
│   │   ├── ProtectedRoute.tsx      # Route protection wrapper
│   │   ├── dashboard/             # Dashboard-specific components
│   │   │   └── DashboardLayout.tsx # Dashboard layout structure
│   │   ├── landing/               # Landing page components
│   │   │   ├── Navbar.tsx         # Navigation bar
│   │   │   ├── HeroSection.tsx    # Hero banner
│   │   │   ├── FeaturesSection.tsx # Features showcase
│   │   │   ├── PainPointsSection.tsx # Problem statement
│   │   │   ├── PricingSection.tsx # Pricing information
│   │   │   ├── CTASection.tsx     # Call-to-action section
│   │   │   └── Footer.tsx         # Footer component
│   │   ├── proposal/              # Proposal-related components
│   │   │   └── ProposalPDFViewer.tsx # PDF viewing component
│   │   └── ui/                    # shadcn/ui components (40+ components)
│   │       ├── button.tsx, card.tsx, input.tsx, etc.
│   │       ├── form.tsx           # Form wrapper component
│   │       ├── toast.tsx          # Toast notifications
│   │       ├── sonner.tsx         # Sonner toast library
│   │       └── use-toast.ts       # Toast hook
│   │
│   ├── pages/                     # Page-level components (routes)
│   │   ├── Index.tsx              # Landing page
│   │   ├── Dashboard.tsx          # Main dashboard
│   │   ├── Proposals.tsx          # Proposals list view
│   │   ├── NewProposal.tsx        # Create/edit proposal
│   │   ├── AnswerLibrary.tsx      # Answer management
│   │   ├── Documents.tsx          # Document management
│   │   ├── Resources.tsx          # Resources/guides
│   │   ├── HelpCenter.tsx         # Help documentation
│   │   ├── Login.tsx              # Login page
│   │   ├── Signup.tsx             # Registration page
│   │   └── NotFound.tsx           # 404 page
│   │
│   ├── contexts/                  # React Context providers
│   │   └── AuthContext.tsx        # Authentication state management
│   │
│   ├── hooks/                     # Custom React hooks
│   │   ├── use-mobile.tsx         # Mobile device detection
│   │   ├── use-toast.ts           # Toast notification hook
│   │   └── useProposal.ts         # Proposal data management
│   │
│   ├── integrations/              # External service integrations
│   │   └── supabase/
│   │       ├── client.ts          # Supabase client initialization
│   │       └── types.ts           # Database type definitions
│   │
│   ├── lib/                       # Utility functions
│   │   └── utils.ts               # Common utility functions
│   │
│   └── test/                      # Testing files
│       ├── setup.ts               # Test configuration
│       └── example.test.ts        # Example test file
│
├── supabase/                      # Supabase configuration
│   ├── config.toml                # Supabase local development config
│   └── migrations/                # Database migration files
│       └── 20260219211349_*.sql   # Migration scripts
│
├── public/                        # Static assets
│   └── robots.txt                 # SEO robots configuration
│
├── Configuration Files
│   ├── vite.config.ts             # Vite build configuration
│   ├── vitest.config.ts           # Vitest testing configuration
│   ├── tsconfig.json              # Base TypeScript configuration
│   ├── tsconfig.app.json          # App TypeScript configuration
│   ├── tsconfig.node.json         # Node TypeScript configuration
│   ├── tailwind.config.ts         # TailwindCSS theme configuration
│   ├── postcss.config.js          # PostCSS plugin configuration
│   ├── eslint.config.js           # ESLint rules
│   ├── components.json            # shadcn/ui configuration
│   ├── package.json               # Project dependencies
│   └── bun.lockb                  # Locked dependency versions (Bun)
│
├── index.html                     # HTML entry point
├── README.md                      # Project README
└── PROJECT_ARCHITECTURE.md        # This file
```

---

## Architecture Overview

### Application Architecture Pattern: Modern React SPA

The application follows a **Component-Driven Architecture** with **Layered Separation of Concerns**:

```
┌─────────────────────────────────────────────────┐
│           User Interface Layer                   │
│  (Pages, Components, UI Library Components)     │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│         State Management Layer                   │
│  (Context API, React Query, React Hook Form)    │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│        Business Logic Layer                      │
│  (Custom Hooks, Utilities, Integrations)        │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│      Data Access Layer                           │
│  (Supabase Client, API Integration)             │
└──────────────────┬──────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────┐
│      Backend Services                            │
│  (Supabase: PostgreSQL, Auth, Real-time)        │
└──────────────────────────────────────────────────┘
```

### Routing Architecture

The application uses **React Router v6** with protected routes:

```
/ (Dashboard - Protected)
├── /login (Public)
├── /signup (Public)
├── /landing (Public)
└── /proposals (Protected)
    ├── /proposals/new (Protected)
    ├── /proposals/:id (Protected)
    ├── /answers (Protected)
    ├── /documents (Protected)
    ├── /resources (Protected)
    └── /help (Protected)
```

**Route Protection**: The `ProtectedRoute` component wraps authenticated routes and redirects unauthenticated users to login.

### State Management Strategy

#### 1. **Authentication State** (React Context API)
- **Provider**: `AuthContext`
- **Located in**: `src/contexts/AuthContext.tsx`
- **Manages**: User session, authentication status, sign-out functionality
- **Data Source**: Supabase Authentication

#### 2. **Server State** (TanStack React Query)
- **Used for**: Fetching and caching proposal data, documents, answers
- **Features**: Automatic caching, background refetching, pagination support
- **Benefits**: Reduces database calls, improves UX with instant updates

#### 3. **Form State** (React Hook Form)
- **Used for**: Managing form inputs in proposal creation and editing
- **Integrated with**: Hookform Resolvers for validation
- **Benefits**: Performance optimization, minimal re-renders

#### 4. **UI State** (Component State)
- **Used for**: Local component UI state (modals, dropdowns, loading states)
- **Pattern**: Lifted state where needed for shared components

### Component Hierarchy

```
App (Root)
├── QueryClientProvider
├── AuthProvider
│   ├── TooltipProvider
│   ├── Toaster (UI notifications)
│   ├── Sonner (Alternative toast)
│   └── BrowserRouter
│       └── Routes
│           ├── Landing Page (Public)
│           ├── Login/Signup (Public)
│           └── Dashboard + Protected Routes
│               ├── Dashboard
│               ├── Proposals List
│               ├── Proposal Editor
│               ├── Answer Library
│               ├── Document Manager
│               ├── Resources
│               └── Help Center
```

---

## Key Architectural Decisions

### 1. **Supabase as Backend**
- **Why**: BaaS reduces backend development complexity
- **Components Used**: 
  - Authentication (managed sessions)
  - PostgreSQL database
  - Real-time subscriptions capability
- **Benefits**: Rapid development, built-in security, scalability

### 2. **shadcn/ui Component Library**
- **Why**: Provides accessible, customizable components without vendor lock-in
- **Integrated with**: TailwindCSS for styling
- **Benefits**: Consistent UI, accessibility compliance, easy theming

### 3. **React Query for Data Management**
- **Why**: Separates server state from UI state
- **Key Features**: Caching, background sync, pagination
- **Benefits**: Better performance, reduced API calls, improved offline support

### 4. **TypeScript for Type Safety**
- **Why**: Catches errors at compile time
- **Used everywhere**: Components, hooks, database types
- **Benefits**: Better IDE support, reduced runtime errors, self-documenting code

### 5. **Vite for Build Tool**
- **Why**: Fast development server, quick builds
- **Alternative**: Replaces Create React App
- **Benefits**: Sub-second HMR, optimized builds, modern JavaScript support

---

## Data Flow

### Authentication Flow
```
User → Login Page → Supabase Auth → Session Created → AuthContext Updated → Protected Routes Available
```

### Proposal Data Flow
```
User Action → NewProposal Component → React Hook Form → Supabase Insert/Update → React Query Cache Updated → UI Reflected
```

### Document Management Flow
```
Upload Document → Supabase Storage → Database Reference → React Query Fetch → Documents Page Display
```

---

## Feature Breakdown

### Dashboard (`src/pages/Dashboard.tsx`)
- Quick proposal creation buttons (RFP, RFI, RFQ)
- Recent proposals display
- Proposal status indicators
- Action shortcuts

### Proposals Management (`src/pages/Proposals.tsx`)
- List all user proposals
- Filter and search capabilities
- Proposal status tracking
- Quick actions (edit, view, delete)

### Proposal Editor (`src/pages/NewProposal.tsx`)
- Rich form for proposal creation/editing
- Answer library integration
- Document attachment support
- Auto-save functionality (via React Query)

### Answer Library (`src/pages/AnswerLibrary.tsx`)
- CRUD operations for reusable answers
- Answer categorization
- Search and filtering
- Integration with proposal editor

### Document Management (`src/pages/Documents.tsx`)
- Document upload interface
- Document organization
- Document preview
- Integration with proposals

### Resources & Help (`src/pages/Resources.tsx`, `src/pages/HelpCenter.tsx`)
- Knowledge base
- User guides
- FAQ section
- Support resources

---

## Development Setup

### Prerequisites
- Node.js (v18+) or Bun runtime
- Supabase account and project
- Git

### Installation
```bash
# Clone repository
git clone <repository-url>
cd rfp-quick-assist

# Install dependencies
bun install
# or npm install

# Setup environment variables
cp .env.example .env.local
# Edit .env.local with your Supabase credentials
```

### Running Development Server
```bash
bun run dev
# or npm run dev

# Opens at http://localhost:8080
```

### Building for Production
```bash
bun run build
# or npm run build

# Output: dist/
```

### Running Tests
```bash
bun run test
# or npm run test

# Watch mode
bun run test:watch
```

### Linting
```bash
bun run lint
```

---

## Environment Variables

Required variables (in `.env.local`):
```
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_PUBLISHABLE_KEY=your-anon-key
```

---

## Database Schema

The application uses Supabase PostgreSQL. Key tables likely include:
- `users` - User profiles (managed by Supabase Auth)
- `proposals` - RFP/RFI/RFQ documents
- `answers` - Answer library entries
- `documents` - Supporting documents
- `proposal_answers` - Junction table linking proposals to answers

(See `supabase/migrations/` for actual schema)

---

## Security Considerations

1. **Authentication**: Handled by Supabase Auth with JWT tokens
2. **Row-Level Security (RLS)**: PostgreSQL policies ensure users only access their data
3. **Protected Routes**: ProtectedRoute component enforces authentication
4. **Type Safety**: TypeScript prevents common security issues
5. **Session Management**: Automatic token refresh via Supabase client

---

## Performance Optimization Strategies

1. **Code Splitting**: React Router lazy loading for pages
2. **Image Optimization**: TailwindCSS + responsive design
3. **Caching**: React Query automatic caching of server state
4. **Lazy Loading**: Components loaded on-demand
5. **Tree Shaking**: Vite removes unused code
6. **CSS**: TailwindCSS only includes used utilities

---

## Testing Strategy

- **Unit Tests**: Vitest with example test setup
- **Integration Testing**: Test component interactions
- **E2E Testing**: (To be configured) - Test full user workflows

Test files located in `src/test/`

---

## Future Enhancement Opportunities

1. **Real-time Collaboration**: Supabase real-time subscriptions for multiple users
2. **AI Integration**: AI-powered proposal suggestions
3. **Template System**: Pre-built proposal templates
4. **Analytics**: Track proposal success metrics
5. **Mobile App**: React Native version
6. **Integration**: Connect with CRM/ERP systems
7. **Offline Support**: Service Worker for offline access
8. **Advanced Search**: Full-text search capabilities

---

## Deployment

The application can be deployed to:
- **Vercel** (Recommended for Vite + React)
- **Netlify**
- **AWS Amplify**
- **Docker** (containerized)

Build output: `dist/` directory contains production-ready files.

---

## Contributing

1. Create feature branch from `main`
2. Follow TypeScript conventions
3. Test changes with `npm run test`
4. Run linter: `npm run lint`
5. Submit pull request

---

## Summary

RFP Quick Assist is a modern, full-featured web application built with current React best practices. It leverages:
- **React 18** with TypeScript for component development
- **Vite** for fast development and optimized builds
- **Supabase** for backend infrastructure and authentication
- **shadcn/ui** for accessible, styled components
- **React Query** for efficient server state management
- **TailwindCSS** for responsive, utility-first styling

The architecture prioritizes developer experience, performance, type safety, and user accessibility while maintaining clear separation of concerns and scalability.
