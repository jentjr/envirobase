# Architecture Decisions

This document records major architectural decisions for Envirobase.

## ADR-001: Database Portability

**Decision:** Support PostgreSQL/PostGIS and Oracle/Oracle Spatial.

SQLAlchemy 2.x provides a shared relational model.

Database-specific features will be isolated in migrations and
database-specific implementations.

SQLite is used for initial development and relational testing.

Database portability is a design goal. Compatibility must be
verified through database-specific integration tests.

## ADR-002: Environmental Data Model

**Decision:** Use a generic environmental data model.

Initial development focuses on groundwater monitoring compliance.

The architecture must also accommodate:

- Groundwater, surface water, soil, and sediment data
- Laboratory analytical results and QA/QC
- Field measurements and low-flow groundwater sampling
- Geotechnical and geological information
- Radionuclide measurements
- Geospatial information
- Regulatory compliance and statistical analysis

## ADR-003: Historical Traceability

**Decision:** Use hybrid versioning and auditing.

Historical regulatory relationships and determinations will be
preserved through effective-dated records.

Other changes may use audited updates.

Original source data must remain traceable.

Effective dates and database recording timestamps represent
different concepts and must be preserved independently.

## ADR-004: Organization Hierarchies

**Decision:** Support arbitrary hierarchy depth.

Current parent relationships support efficient queries.

Historical relationships use effective-dated records.

Database-level circular relationship prevention is required
before production use.

## ADR-005: Statistical Interoperability

**Decision:** Separate statistical analysis from environmental
data storage.

Envirobase will support:

- Python and R database connectivity
- Sanitas and EPA ProUCL exports
- API-based analytical datasets

Statistical results must retain sufficient information
for reproducibility, including input datasets, methods,
software versions, and analysis parameters.

## ADR-006: Python Development

**Decision:** Use Python with SQLAlchemy 2.x, Alembic,
Pydantic, and pytest.

Pixi manages the development environment and dependencies.

uv may be used for Python package management where appropriate.

R and Python environments may remain separate while
communicating through documented data interfaces.

## ADR-007: Spatial Data

**Decision:** Support local PostGIS storage and integration
with enterprise Oracle Spatial systems.

Source coordinates, coordinate reference systems, and
transformations must remain traceable.

Spatial database implementations will be validated separately.

## ADR-008: Security

**Decision:** Design for multiple organizations.

The initial deployment is intended for a single organization,
but the architecture must support additional organizations.

Enterprise authentication integration is deferred.

Multi-organization data isolation and authorization enforcement
must be implemented and tested before production use.

## ADR-009: Historical Organization Relationships

**Decision:** Support multiple simultaneous parent relationships
distinguished by relationship type.

Examples include legal ownership, management responsibility,
and organizational reporting.

Historical relationships use:

- Inclusive effective start dates
- Exclusive effective end dates
- NULL end dates for open-ended relationships
- Recording timestamps independent of effective dates

The intended business rule is one parent per child and
relationship type during any effective period.

Current parent references remain available for efficient queries.

Temporal overlap prevention and synchronization between current
and historical relationships remain to be implemented.

Temporal overlap detection uses half-open intervals.

PostgreSQL will enforce nonoverlapping assignments through
database exclusion constraints.

SQLite provides initial application-level validation,
while Oracle will require a separate database implementation.

### Open Design Question

Determine whether effective-dated relationships should be
authoritative, with current parent references maintained as
derived values.

This decision must be resolved before implementing
historical relationship synchronization.