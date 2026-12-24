# PyCommerce

E-commerce Microservices Platform built with Python and FastAPI.

## Technology Stack

- Python 3.12
- FastAPI
- Uvicorn
- SQLAlchemy 2
- Pydantic v2
- PostgreSQL
- Alembic
- Redis
- RabbitMQ
- JWT
- HTTPX
- Pytest
- Docker
- Docker Compose
- Prometheus
- Grafana

## Microservices

| Service | Responsibility |
|---|---|
| User Service | User management and authentication |
| Catalog Service | Products and categories |
| Inventory Service | Stock management and reservations |
| Order Service | Order management |
| Payment Service | Payment processing |
| Notification Service | Email and notifications |

## Architecture Principles

- Database per Service
- Independent microservices
- REST API for synchronous communication
- RabbitMQ for asynchronous communication
- Redis for caching
- API Gateway as the entry point
- Saga Pattern for distributed transactions
- Transactional Outbox for reliable event publishing

## Project Structure

```text
pycommerce/
├── services/
│   ├── user_service/
│   ├── catalog_service/
│   ├── inventory_service/
│   ├── order_service/
│   ├── payment_service/
│   └── notification_service/
├── api_gateway/
├── shared/
├── infrastructure/
├── tests/
├── scripts/
├── docs/
├── .env.example
├── .gitignore
├── .dockerignore
├── docker-compose.yml
└── README.md
```

## Development Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install User Service dependencies:

```bash
pip install -r services/user_service/requirements.txt
```

## Running User Service

```bash
cd services/user_service
uvicorn app.main:app --reload --port 8001
```

API documentation:

```text
http://127.0.0.1:8001/docs
```

## Database Migrations

User Service uses SQLAlchemy 2 and Alembic for database management.

Run migrations:

```bash
cd services/user_service
PYTHONPATH=.. alembic upgrade head
```

Check current migration:

```bash
PYTHONPATH=.. alembic current
```

Generate a new migration:

```bash
PYTHONPATH=.. alembic revision --autogenerate -m "migration description"
```

View migration history:

```bash
PYTHONPATH=.. alembic history
```

## Development Progress

- [x] Stage 0: Project architecture and initial structure
- [x] Stage 1: Initial FastAPI User Service and Health Check
- [x] Stage 2: PostgreSQL integration with SQLAlchemy 2
- [x] Stage 3: Database migrations with Alembic
- [ ] Stage 4: User domain and database models
- [ ] Stage 5: User CRUD APIs
- [ ] Stage 6: Authentication and JWT
- [ ] Future stages: Other microservices and infrastructure

## License

Educational project.