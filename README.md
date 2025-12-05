# MicroSaaS Backend – FastAPI + PostgreSQL + Docker

Estrutura mínima de backend para seu MicroSaaS:

- FastAPI como API HTTP
- PostgreSQL como banco de dados
- SQLAlchemy ORM
- Dockerfile para empacotamento
- docker-compose para desenvolvimento local

## Subir localmente com Docker

```bash
cp .env.example .env
docker compose up --build
```

A API ficará disponível em: `http://localhost:8000`

## Endpoints principais

- `GET /health` – Teste rápido
- `POST /register` – Cria usuário
- `POST /login` – Valida usuário/senha
- `POST /userdata/me?user_id=...` – Cria/atualiza dados
- `GET /userdata/me?user_id=...` – Consulta dados
