# CapPlanner

An AI-powered capacity planning system that unifies demand forecasting, real-time utilization, cost tracking, risk analysis, and scenario modeling into a single decision surface. Learns from historical data to get smarter over time.

## What It Does

| Feature | Description |
|---------|-------------|
| **Dashboard** | Team capacity at a glance -- who's available, who's overloaded |
| **Demand Forecast** | AI predicts future resource needs from historical patterns (Jira velocity, Tempo timesheets) |
| **Scenario Modeler** | "What if we add 2 contractors?" or "What if Project X slips?" -- describe scenarios in plain English |
| **Cost Analysis** | Dollar impact of capacity decisions, tied to Oracle EBS financials |
| **Alerts** | AI-classified notifications when teams are over capacity or projects are at risk |
| **Reports** | AI-generated summaries for leadership and finance reviews |

## Who Uses It

Internal tool for managers, directors, SCRUM masters, and finance/FinOps folks.

| Role | Access |
|------|--------|
| **Super Admin** | Full access to everything, system configuration |
| **Director** | All teams, budget approval, settings |
| **Manager / SCRUM Master** | Team capacity, forecasts, scenarios |
| **Finance / FinOps** | Cost dashboards, financial reports |

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14 + Tailwind CSS + shadcn/ui |
| Backend | FastAPI (Python 3.12) |
| Database | PostgreSQL 16 |
| Cache | Redis 7 |
| AI | Azure OpenAI + scikit-learn |
| Auth | Azure AD (Entra ID) via OIDC |
| Infrastructure | Terraform on Azure |
| Containers | Docker Compose (local), Azure Container Apps (production) |

## Data Sources

| Source | What It Provides |
|--------|-----------------|
| **Jira** | Work items, sprints, velocity |
| **Oracle EBS** | Financials, budgets, actuals, labor costs |
| **Tempo** | Timesheets, logged hours, work schedules |
| **Entra ID** | People, roles, org structure (via Microsoft Graph) |

## Prerequisites

| Tool | Install |
|------|---------|
| Docker Desktop | [docker.com](https://www.docker.com/products/docker-desktop/) |
| Git | `brew install git` |
| Node.js 20+ | `brew install node` |
| Python 3.12+ | `brew install python@3.12` |

## Setup

1. Clone the repo:

```bash
git clone https://github.com/sealmindset/capplanner.git
cd capplanner
```

2. Create your environment file:

```bash
cp backend/.env.example backend/.env
# Edit backend/.env with your credentials
```

3. Start everything with Docker:

```bash
docker-compose up
```

4. Open the app:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api/docs
- PostgreSQL: localhost:5432
- Redis: localhost:6379

## Project Structure

```
capplanner/
  frontend/                     # Next.js 14 application
    src/
      app/                      # Pages (dashboard, capacity, forecast, scenarios, costs, alerts, reports, admin, profile)
      components/               # Reusable UI components
      lib/                      # API client, permissions, utilities
  backend/                      # FastAPI application
    app/
      api/routes/               # 9 route modules (30+ endpoints)
      ai/                       # AI engines (forecasting, scenarios, recommendations)
      integrations/             # Jira, Oracle EBS, Tempo, Entra ID clients
      models/                   # 14 SQLAlchemy models
      core/                     # Config, database, permissions
      services/                 # Audit logging
    tests/                      # pytest tests
  infrastructure/               # Terraform for Azure
  docker-compose.yml            # Local development environment
  .make-it/                     # Build context from /make-it
```

## AI Engines

### Demand Forecasting
Uses scikit-learn (Gradient Boosting) trained on historical Jira velocity and Tempo timesheet data to predict future capacity needs. Azure OpenAI generates human-readable recommendations for identified gaps.

### Scenario Modeling
Accepts plain English descriptions ("What if we hire 3 engineers and delay Project X?"), parses them with Azure OpenAI, and models the impact on capacity, cost, and timelines.

### Recommendations
Generates dashboard insights, cost optimization suggestions, and alert classifications based on current capacity state.

### Prompt Management
Tier 3 prompt management platform with 6 database tables, full CRUD API, versioning, analytics, and admin UI. All AI prompts are stored in the database and editable without code changes.

## Security

- OIDC authentication (Azure AD / Entra ID)
- Permission-based RBAC (`has_permission()`, never role string checks)
- Security headers (X-Frame-Options, CSP, HSTS, X-Content-Type-Options)
- Parameterized database queries (SQLAlchemy, no string concatenation)
- Input validation on all endpoints (Pydantic v2)
- Audit logging for auth and admin actions
- Secrets in `.env` (local), Azure Key Vault (production)

## Deployment

Infrastructure is defined in Terraform under `infrastructure/`. Target environment:

- Azure Container Apps (frontend + backend)
- Azure Database for PostgreSQL Flexible Server
- Azure Cache for Redis
- Azure Key Vault
- Azure OpenAI Service

Terraform generates the plan but never applies it directly -- DevOps reviews before provisioning.

## License

Internal use.
