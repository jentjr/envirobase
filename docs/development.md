# Development Guide

## Requirements

- Pixi
- Git
- Visual Studio Code (recommended)

Python 3.11+ is managed through the Pixi development environment.

PostgreSQL/PostGIS is optional during initial development.

## Environment Setup

Clone the repository:

```powershell
git clone https://github.com/jentjr/envirobase.git
cd envirobase
```

Install the development environment:

```powershell
pixi install -e dev
```

Pixi installs the project's Python dependencies and development tools
using the configuration in `pyproject.toml`.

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

The current test suite contains 12 SQLite-based tests covering
organization models, relationships, and basic integrity constraints.

## Database Testing

SQLite is used for initial relational model testing.

The test configuration:

- Translates named database schemas into SQLite's default namespace.
- Enables SQLite foreign-key enforcement.
- Creates an isolated database for each test.

PostgreSQL/PostGIS integration testing is planned to validate:

- Database-specific constraints
- Native schema behavior
- Spatial data types and queries
- Database migrations

SQLite testing does not establish PostgreSQL or Oracle compatibility.

## Historical Relationship Testing

Historical organization relationships are tested using SQLite.

Current tests verify:

- Historical relationship creation
- Foreign-key integrity
- Direct self-reference prevention
- Effective-date validation
- Multiple relationship types
- Organizational-unit relationship persistence
- Correct ORM relationship directions

The following tests remain planned:

- Temporal overlap prevention
- Circular hierarchy prevention
- Current and historical relationship synchronization
- Database-specific integrity enforcement

## Temporal Validation Tests

The temporal test suite covers:

- Overlapping effective periods
- Adjacent effective periods
- Open-ended relationships
- Nonoverlapping relationships
- Invalid date intervals

Run the tests with:

    pixi run -e dev pytest tests/test_temporal.py -v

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

Alembic migration infrastructure is planned but not yet configured.

During initial SQLite testing, SQLAlchemy `metadata.create_all()`
creates temporary test tables.

Production database schemas must be managed through migrations,
not `metadata.create_all()`.

## Contributing

Contributions should include appropriate tests and pass existing
linting and testing checks.

Run the following before submitting changes:

```powershell
pixi run -e dev ruff check .
pixi run -e dev pytest -v
```