# Development Guide

## Requirements

- Python 3.11+
- Pixi
- Git
- Visual Studio Code (recommended)

PostgreSQL/PostGIS is optional during initial development.

## Environment Setup

Clone the repository:

```powershell
git clone https://www.github.com/jentjr/envirobase.git
cd envirobase
```

Install the development environment:

```powershell
pixi install -e dev
```

## Testing

Run all tests:

```powershell
pixi run -e dev pytest -v
```

Run code quality checks:

```powershell
pixi run -e dev ruff check .
```

Apply automatic lint fixes:

```powershell
pixi run -e dev ruff check . --fix
```

Format Python files:

```powershell
pixi run -e dev ruff format .
```

## Database Testing

SQLite is used for initial relational model testing.

The test configuration translates named database schemas into SQLite's default namespace.

SQLite foreign-key enforcement is explicitly enabled.

PostgreSQL/PostGIS integration tests will validate:

- Database-specific constraints
- Native schema behavior
- Spatial data types
- Spatial queries
- Database migrations

## Development Conventions

- Follow PEP 8 and modern Python conventions.
- Use Python type annotations.
- Use SQLAlchemy 2.x declarative models.
- Keep database operations separate from business logic.
- Use Alembic for schema migrations.
- Add regression tests for identified defects.
- Preserve scientific and regulatory meaning in data transformations.

## Database Changes

Database schema changes should be accompanied by:

1. Updated SQLAlchemy models.
2. Alembic migrations.
3. Automated tests.
4. Documentation updates when behavior changes.

Do not modify production schemas using SQLAlchemy metadata.create_all().

## Contributing

Contributions should include tests for new functionality and pass existing linting and testing checks.