```markdown
# Architecture Decisions

This document records major design decisions for Envirobase.

## ADR-001: Database Portability

**Decision:** Support PostgreSQL/PostGIS and Oracle/Oracle Spatial.

SQLAlchemy provides a shared relational model.

Database-specific features will be isolated in migrations
and database-specific implementations.

SQLite is used for initial development testing.

## ADR-002: Environmental Data Model

**Decision:** Use a generic environmental data model.

The architecture must accommodate environmental media,
geotechnical data, field measurements, QA/QC, and radiochemistry.

## ADR-003: Historical Traceability

**Decision:** Use hybrid versioning and auditing.

Historical regulatory relationships and determinations will
be preserved through effective-dated records.

Other changes may use audited updates.

Original source data must remain traceable.

## ADR-004: Organization Hierarchies

**Decision:** Support arbitrary hierarchy depth.

Current parent relationships will support efficient queries.

Historical relationships will use effective-dated records.

Database-level circular relationship prevention is required
before production use.

## ADR-005: Statistical Interoperability

**Decision:** Separate statistical analysis from environmental
data storage.

Support:

- Python and R database connectivity
- Sanitas and ProUCL exports
- API-based analytical datasets

Statistical results must retain sufficient information
for reproducibility.

## ADR-006: Python Development

**Decision:** Use Python with SQLAlchemy 2.x, Alembic,
Pydantic, and pytest.

Pixi manages the development and dependency environment.

R and Python environments may remain separate while
communicating through documented data interfaces.

## ADR-007: Spatial Data

**Decision:** Support local PostGIS storage and integration
with enterprise Oracle Spatial systems.

Source coordinate information and transformations must
remain traceable.

## ADR-008: Security

**Decision:** Design for multiple organizations.

Initial deployment requirements are organization-specific,
but the underlying architecture must remain extensible.

Enterprise authentication integration is deferred.