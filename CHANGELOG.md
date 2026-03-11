# Changelog

## [0.1.0] - 2026-03-10

### Added
- Initial application build via /make-it
- Next.js 14 frontend with Tailwind CSS and shadcn/ui components
- FastAPI backend with SQLAlchemy async models
- 11 pages: Login, Dashboard, Team Capacity, Demand Forecast, Scenario Modeler, Cost Analysis, Alerts, Reports, Admin, AI Management, Profile
- 30+ API endpoints across 9 route modules
- Azure AD (Entra ID) OIDC authentication
- Permission-based RBAC with 4 roles (super_admin, director, manager, finance)
- AI Forecasting Engine (scikit-learn + Azure OpenAI)
- AI Scenario Modeling Engine with natural language input
- AI Recommendation Engine (insights, cost optimizations, alert classification)
- AI Prompt Management Platform (Tier 3 -- 6 tables, full CRUD API)
- Integration clients for Jira, Oracle EBS, Tempo, Entra ID
- Docker Compose for local development (PostgreSQL 16, Redis 7)
- Terraform infrastructure for Azure (Container Apps, PostgreSQL, Redis, Key Vault, OpenAI)
- Security headers middleware
- Audit logging service
- Unit tests for permissions and health check
- 14 database models with UUID primary keys and timestamps
