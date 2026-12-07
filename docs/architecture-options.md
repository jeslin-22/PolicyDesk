# PolicyDesk – Three Architecture Options

## 1. Simplest Architecture

### Architecture
- React Browser
- Starlette Web Application
- SQLite Database
- Background Worker
- External Model API

### Mermaid Diagram

```mermaid
flowchart TD
    U[Employee] --> B[React Browser]
    B --> API[Starlette Application]
    API --> DB[(SQLite Database)]
    API --> AI[Model API]
    W[Background Worker] --> DB
```

### Cost Drivers
- Hosting cost
- Model API usage
- Database storage

### Main Failure
If the single server fails, the entire application becomes unavailable.

### Security Boundary
The server checks user permissions before accessing organisation and department data. Personal information is masked before model calls.

### Team Skills
- Python
- React
- SQL
- Basic deployment

## 2. Balanced Architecture

### Architecture
- React Frontend
- Multiple Starlette Application Instances
- PostgreSQL Database
- Redis Cache and Rate Limiter
- Background Worker
- External Model API
- Prometheus Monitoring

### Mermaid Diagram

```mermaid
flowchart TD
    U[Employees] --> LB[Load Balancer]
    LB --> API1[Application Instance 1]
    LB --> API2[Application Instance 2]
    API1 --> DB[(PostgreSQL)]
    API2 --> DB
    API1 --> R[Redis Cache]
    API2 --> R
    API1 --> AI[Model API]
    W[Background Worker] --> DB
    PR[Prometheus Monitoring] --> API1
```

### Cost Drivers
- Multiple application servers
- PostgreSQL hosting
- Redis hosting
- Model API usage
- Monitoring

### Main Failure
Database failure may affect all application instances.

### Security Boundary
Authentication, organisation-level access control, department-level access control and data masking are enforced by the backend.

### Team Skills
- Python backend development
- React
- PostgreSQL
- Redis
- Cloud deployment
- Monitoring

## 3. Most Scalable Architecture

### Architecture
- React Frontend
- API Gateway
- Multiple Independent Services
- PostgreSQL
- Redis
- Message Queue
- Object Storage
- Background Workers
- Monitoring

### Mermaid Diagram

```mermaid
flowchart TD
    U[Employees] --> GW[API Gateway]
    GW --> AUTH[Authentication Service]
    GW --> Q[Question Service]
    GW --> T[Ticket Service]
    Q --> DB[(PostgreSQL)]
    T --> DB
    Q --> R[Redis Cache]
    Q --> AI[Model API]
    T --> MQ[Message Queue]
    MQ --> W[Background Workers]
    W --> OS[Object Storage]
    M[Monitoring] --> GW
```

### Cost Drivers
- Multiple services
- Managed database
- Message queue
- Object storage
- Monitoring
- Model API usage

### Main Failure
Service communication failures and message queue problems may affect operations.

### Security Boundary
Each service validates authentication and permissions. Organisation data is isolated, and sensitive information is masked.

### Team Skills
- Microservices
- Cloud infrastructure
- PostgreSQL
- Redis
- Message queues
- Security
- DevOps and monitoring

## 4. Recommendation

Recommended Architecture: Balanced Architecture.

### Reasons
1. It supports multiple application instances.
2. PostgreSQL provides better support for growing data and multiple servers.
3. Redis improves caching and rate limiting.
4. It is less complex than microservices.
5. It provides a reasonable balance between cost, performance and maintainability.

## 5. Evidence That Could Change the Decision

I would consider the scalable architecture if:
- User traffic grows significantly.
- Different modules require independent scaling.
- Multiple development teams work on separate services.
- Background jobs become difficult to manage.

I would continue with the simplest architecture if:
- The number of users remains small.
- Traffic stays within the current limits.
- The budget is very limited.