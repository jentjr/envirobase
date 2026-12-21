```markdown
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

Supported and planned database platforms:

| Database | Purpose | Status |
|---|---|---|
| SQLite | Local development and unit testing | Implemented |
| PostgreSQL | Primary relational database | Planned |
| PostGIS | Geospatial functionality | Planned |
| Oracle | Enterprise database compatibility | Planned |
| Oracle Spatial | Enterprise geospatial integration | Planned |

Database-specific constraints and spatial functionality will be
implemented separately where necessary.

## Database Schemas

### Core

Organizations, facilities, projects, monitoring programs,
users, permissions, and audit information.

### Reference

Analytes, parameters, measurement units, analytical methods,
qualifiers, and controlled vocabularies.

### Asset

Environmental units, monitoring locations, wells, borings,
construction information, surveys, and spatial features.

## Organization Hierarchies

Organizations and organizational units support hierarchical
relationships of arbitrary depth.

The design uses:

- UUID primary keys
- Self-referencing foreign keys
- Composite foreign keys for organizational ownership
- Unique business identifiers
- Database constraints for direct self-reference prevention

Historical hierarchy tracking will use a hybrid approach:

- Current parent references for efficient queries
- Effective-dated relationship history
- Audit records for changes

Circular hierarchy prevention remains to be implemented.

## Data Integrity

Integrity is enforced through:

- Primary keys
- Foreign keys
- Unique constraints
- Check constraints
- Application validation
- Automated tests

Database-specific integrity rules will be tested against their
respective database engines.

## Statistical Integration

Statistical applications will consume validated environmental data
through database connections, exports, or APIs.

Analysis configurations, software versions, input datasets,
and statistical determinations will be preserved to support
reproducibility.

## Security

The architecture supports multiple organizations.

Initial development focuses on database structures and access-control
models. Enterprise authentication and authorization enforcement
will be implemented in subsequent development stages.
