
flowchart TD
    S[Student] -->|View Results| P[Exam Results Portal]
    A[Exam Administrator] -->|Upload Results| P
    P -->|Get Results| D[University Exam Database]

    flowchart TD
    S[Student] --> B[Web Browser]
    B --> F[Frontend Application]
    F -->|API Request| BE[Backend Server]
    BE --> D[(Exam Results Database)]


    ## Two Architecture Options

### Option 1: Single Server
- Advantage: Simple and low cost.
- Trade-off: May become slow when thousands of students access results.

### Option 2: Multiple Servers with Load Balancer
- Advantage: Handles heavy traffic and distributes requests.
- Trade-off: More expensive and complex.

## Recommended Option

Option 2: Multiple Servers with Load Balancer.

Reason:
During result publication, thousands of students may access the portal at the same time. Multiple servers help manage heavy traffic.

## Day 5 - Architecture Diagram Practice

### Context Diagram
flowchart LR
    E[Employee] --> P[PolicyDesk]
    S[Support Agent] --> P
    A[Administrator] --> P
    T[AI Assistant using MCP] --> P
    O[Monitoring] --> P
    P --> M[Model Provider: Gemini or OpenAI API]

### Container Diagram
flowchart LR
    B[Browser: React] -->|HTTPS JSON| API[Web App: Starlette]
    API --> DB[(SQLite Database)]
    W[Worker] --> DB
    API -->|Masked question + allowed passages| LLM[Model API]
    API --> ML[Ticket Model File]
    PR[Prometheus] -->|/metrics| API



    ## Break It on Purpose

**New constraint:** All data must stay inside the company's network.

### Decisions that change

1. **Model Provider:** External Gemini or OpenAI APIs cannot receive company data. Use an approved on-premises or privately hosted model.
2. **Database:** Host the database inside the company's network.
3. **Application:** Deploy the backend and frontend within the company's network.
4. **Worker and Cache:** Keep background workers and cache services inside the approved network.
5. **Monitoring and Backups:** Store logs, monitoring data and backups within the company's approved infrastructure.
6. **Security:** Use network restrictions, authentication and access control.

### Decisions that remain

- Modular monolith architecture can remain.
- Shared database can remain with organisation-level access control.
- Human approval for ticket creation remains.

**Conclusion:** The architecture needs changes to deployment and model hosting, but microservices are not required just because data must stay inside the company network.