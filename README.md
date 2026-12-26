# Envirobase

Envirobase is an open-source, Python-based environmental data management
system designed to support environmental monitoring, regulatory compliance,
and scientific analysis.

The project aims to provide a flexible alternative to commercial
environmental data management systems, with an emphasis on data integrity,
traceability, interoperability, and reproducibility.

## Scope

Initial development focuses on groundwater monitoring compliance.

The underlying data model is designed to accommodate:

- Groundwater, surface water, soil, and sediment monitoring
- Laboratory analytical results and QA/QC data
- Field measurements and low-flow groundwater sampling
- Geotechnical and geological information
- Radionuclide measurements
- Geospatial data
- Regulatory standards and compliance determinations
- Statistical analyses and associated metadata

## Technology

- Python 3.11+
- SQLAlchemy 2.x
- SQLite (development testing)
- PostgreSQL/PostGIS (planned)
- Oracle Database/Oracle Spatial (planned)
- Alembic
- Pydantic
- FastAPI (planned)
- pytest
- Ruff
- Pixi

## Architecture

Envirobase separates environmental data storage from regulatory
interpretation and statistical analysis.

The initial database architecture includes:

- `core`: Organizations, facilities, projects, monitoring programs,
  security, and auditing.
- `reference`: Environmental parameters, analytes, units, analytical
  methods, and controlled vocabularies.
- `asset`: Environmental units, monitoring locations, wells, borings,
  and spatial information.

Additional schemas will support sampling, analytical results,
field measurements, quality assurance, regulatory compliance,
and statistical analysis.

See [Architecture](docs/architecture.md) for additional details.

## Development Status

**Status: Early development (v0.1.0)**

Currently implemented:

- SQLAlchemy organization and organizational-unit models
- Parent-child organization relationships
- Effective-dated historical relationship models
- Multiple organization relationship types
- Basic relational integrity constraints
- Reusable effective-date interval validation
- SQLite-based automated tests
- Code quality checks with Ruff

Planned:

- Temporal overlap and circular hierarchy enforcement
- Historical relationship synchronization and auditing
- PostgreSQL/PostGIS integration tests
- Alembic database migrations
- Environmental sampling and analytical results
- Regulatory compliance data models
- Statistical software integration
- REST API

The project is not currently intended for production regulatory use.

## Development

Install the project environment:

```powershell
pixi install -e dev
```

Run tests:

```powershell
pixi run -e dev pytest -v
```

Run code quality checks:

```powershell
pixi run -e dev ruff check .
```

Format code:

```powershell
pixi run -e dev ruff format .
```

See the [Development Guide](docs/development.md) for additional information.

## Statistical Interoperability

Envirobase is intended to support:

- Direct database access through Python and R
- Data exports for Sanitas and EPA ProUCL
- API-based access to validated environmental datasets
- Reproducible statistical analyses

Statistical calculations will remain independent of the underlying environmental database.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## Disclaimer

Envirobase is under active development. Database structures, APIs, and functionality may change before the first stable release.

Users are responsible for independently validating analytical and regulatory outputs before relying on them for compliance decisions.
