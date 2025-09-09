# Multi-Agent SSRS Testing Framework

This project contains a multi-agent system for automating the testing of SQL Server Reporting Services (SSRS) reports, specifically tailored for banking and regulatory compliance needs.

## Overview

The framework is built with Python and Celery, and consists of several specialized agents that collaborate to perform different types of validation:

- **Dataset Validation Agent (DVA):** Validates SQL data and logic.
- **Report Rendering Agent (RRA):** Automates report rendering and visual checks.
- **Compliance Agent (CA):** Enforces regulatory rules.
- **Regression Agent (RA):** Compares reports against golden snapshots.
- **UI Workflow Agent (UWA):** Simulates user interactions with the SSRS portal.
- **Audit & Logging Agent (ALA):** Records all results in a tamper-proof database.
- **Monitoring & Orchestration Agent (MOA):** Schedules and monitors test runs.

## Local Development

This project uses Docker and `docker-compose` for local development.

1.  Ensure you have Docker installed.
2.  Run the following command to build the images and start all services (Redis, PostgreSQL, MinIO, Celery workers):

```bash
docker-compose up --build
```

The services will be available at:
- **MinIO Console:** http://localhost:9001
- **Flower (Celery Monitor):** http://localhost:5555
- **PostgreSQL:** `localhost:5432`
- **Redis:** `localhost:6379`
