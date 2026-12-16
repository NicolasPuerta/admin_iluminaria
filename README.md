# Admin Iluminaria

Monorepo del proyecto **Admin Iluminaria**.

## Estructura del repositorio

```text
.
├── .github/                  # Workflows de CI/CD y configuración de Dependabot
├── backend/                  # API REST (FastAPI + SQLAlchemy async + Alembic + PostgreSQL)
│   ├── alembic/              # Migraciones de base de datos
│   ├── app/
│   │   ├── api/v1/           # Endpoints HTTP v1
│   │   ├── core/             # Configuración, seguridad y dependencias core
│   │   ├── models/           # Modelos ORM (SQLAlchemy)
│   │   ├── repositories/     # Acceso a datos
│   │   ├── schemas/          # Esquemas de validación (Pydantic)
│   │   ├── services/         # Lógica de negocio
│   │   └── utils/            # Utilidades compartidas del backend
│   ├── scripts/              # Scripts operativos y de mantenimiento
│   ├── tests/                # Pruebas unitarias, de integración y fixtures
│   ├── Dockerfile            # Imagen Docker del backend
│   └── pyproject.toml        # Dependencias y configuración Python
├── frontend/                 # Aplicación web (React + TypeScript + Vite)
│   ├── src/
│   │   ├── app/              # Entrada de la app, providers globales y router
│   │   ├── components/       # Componentes compartidos (ui, layouts, errors)
│   │   ├── config/           # Variables de entorno y configuración
│   │   ├── features/         # Módulos por dominio (dashboard, clients, products, sales, locations, references)
│   │   ├── hooks/            # Custom hooks reutilizables
│   │   ├── lib/              # Cliente HTTP y configuración de librerías
│   │   ├── types/            # Tipos TypeScript compartidos
│   │   └── utils/            # Funciones auxiliares puras
│   ├── Dockerfile            # Imagen Docker multi-stage con Nginx
│   ├── nginx.conf            # Configuración Nginx (SPA + proxy /api/)
│   └── package.json          # Dependencias y scripts npm
├── docker-compose.yml        # Orquestación local (db, backend, frontend)
└── .gitignore                # Exclusiones de Git para backend y frontend
```

## Inicio rápido con Docker

```bash
docker compose up --build
```

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
