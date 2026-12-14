<div align="center">
  <h1>AI Data Agent</h1>
  <p><strong>Turn natural-language data tasks into a guided database workflow.</strong></p>
  <p>
    <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
    <img alt="OpenAI" src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white">
    <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white">
    <img alt="GitHub" src="https://img.shields.io/badge/GitHub%20API-181717?style=for-the-badge&logo=github&logoColor=white">
  </p>
</div>

---

## Overview

AI Data Agent is an agentic AI project for automating database-oriented work. Its documented goals include generating DDL and data transformations, creating pull requests, and supporting deployment through CI/CD.

## Project workflow

```text
Data task  ->  AI agent  ->  DDL and transformations  ->  Pull request  ->  CI/CD
```

## Capabilities

| Area | Project focus |
| --- | --- |
| Database changes | Generate DDL and transformation logic |
| Review | Create pull requests for proposed changes |
| Delivery | Connect approved work to automated deployment |

## Technology

The current dependency list includes OpenAI, PyGithub, and PostgreSQL connectivity through `psycopg2-binary`.

## Repository map

| Path | Purpose |
| --- | --- |
| `agent/` | Agent and tool modules |
| `config/` | Database configuration |
| `migrations/` | Database initialization SQL |
| `requirements.txt` | Python dependencies |

## Setup

```bash
python -m pip install -r requirements.txt
```

Configure the database and model credentials for your environment before running the agent. Do not commit credentials to the repository.
