# Architecture

## Design Principles

Envirobase follows these principles:

1. Preserve original environmental observations.
2. Separate observations from regulatory interpretations.
3. Maintain data provenance and historical traceability.
4. Use normalized relational data models.
5. Support multiple database platforms.
6. Provide interoperable access for analytical applications.
7. Enforce data integrity at the database level where practical.

## Database Architecture

Envirobase uses SQLAlchemy 2.x to define a shared relational model.

The database strategy includes:

| Database | Purpose | Status |
|---|---|---|
| SQLite | Local development and relational testing | Implemented |
| PostgreSQL | Primary relational database | Planned |
| PostGIS | Geospatial functionality | Planned |
| Oracle | Enterprise database compatibility | Planned |
| Oracle Spatial | Enterprise geospatial integration | Planned |

Database-specific constraints, migrations, and spatial functionality
will be implemented separately where necessary.

SQLite tests validate the shared relational model but do not establish
PostgreSQL or Oracle compatibility.

## Database Schemas

The planned relational architecture is organized into three
foundational schemas.

### Core

Organizations, facilities, projects, monitoring programs,
users, permissions, and auditing.

Currently implemented ORM models cover organizations,
organizational units, and historical parent relationships.

### Reference

Analytes, parameters, measurement units, analytical methods,
qualifiers, and controlled vocabularies.

### Asset

Environmental units, monitoring locations, wells, borings,
construction information, surveys, and spatial features.

The `reference` and `asset` schemas are currently design-stage
components.

Additional schemas will support sampling, analytical results,
field measurements, quality assurance, regulatory compliance,
and statistical analysis.

## Organization Hierarchies

Organizations and organizational units support hierarchical
relationships of arbitrary depth.

The current implementation includes:

- UUID primary keys
- Self-referencing foreign keys
- Composite foreign keys enforcing organizational ownership
- Unique business identifiers
- Database constraints preventing direct self-parenting

### Current and Historical Relationships

Envirobase uses a hybrid hierarchy model.

**Current relationships** use parent identifiers for efficient
navigation and queries.

**Historical relationships** use effective-dated records to preserve
organizational structures over time.

Historical relationships support multiple simultaneous parents
distinguished by relationship type.

Examples include:

- Legal ownership
- Management responsibility
- Organizational reporting

The intended business rule permits one parent per child and
relationship type during any effective period.

Different relationship types may have different parents
simultaneously.

### Temporal Conventions

Historical relationships use:

- Inclusive effective start dates
- Exclusive effective end dates
- NULL end dates for open-ended relationships
- Recording timestamps to distinguish when information was entered

For example, a relationship valid throughout 2026 is represented as:

- Start: `2026-01-01`
- End: `2027-01-01`

The current implementation validates individual date intervals
but does not yet prevent overlapping relationships.

### Temporal Integrity

Historical relationships use half-open effective-date intervals:
inclusive start dates and exclusive end dates.

A NULL end date represents an open-ended relationship.

The application includes a reusable interval-overlap validation
utility.

Database-level overlap enforcement remains planned for PostgreSQL
and Oracle.

### Planned Integrity Enforcement

The following remain to be implemented:

- Temporal overlap prevention
- Circular hierarchy prevention
- Synchronization between current and historical relationships
- Immutable audit records
- Historical correction and approval workflows

## Data Integrity

The current implementation uses:

- Primary keys
- Foreign keys
- Unique constraints
- Check constraints
- Automated SQLite tests

Application-level validation and additional database-specific
integrity rules are planned.

PostgreSQL and Oracle implementations will require separate
integration testing.

## Statistical Integration

Statistical applications will consume validated environmental data
through:

- Direct database connections
- Standardized data exports
- Application programming interfaces (APIs)

Planned integrations include Python, R, Sanitas, and EPA ProUCL.

Statistical calculations will remain independent of environmental
data storage.

Analysis configurations, software versions, input datasets,
and statistical determinations will be preserved to support
reproducibility.

## Security

Envirobase is designed to support multiple organizations.

Initial development focuses on relational data structures.
Role-based permissions, organizational access controls,
and enterprise authentication integration are planned.

Security enforcement must be implemented and tested before
production deployment.
