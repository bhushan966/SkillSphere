# SkillSphere

# Database Architecture

**Document ID:** SYS-006
**Version:** 1.0
**Status:** Draft
**Last Updated:** July 2026

---

# Purpose

The Database Architecture defines how information is stored, managed, protected, and accessed throughout the SkillSphere platform.

Rather than relying on a single database technology, SkillSphere adopts a polyglot persistence strategy where each storage technology is selected according to the characteristics of the data it manages.

The objective is to achieve scalability, reliability, maintainability, performance, and flexibility while preserving clear ownership and consistency.

---

# Philosophy

Storage technologies should be chosen according to business needs—not convenience.

Every dataset should have:

- One authoritative owner
- A defined lifecycle
- Appropriate consistency guarantees
- Clear access patterns
- Appropriate storage technology

No database should become a dumping ground for unrelated information.

---

# Database Principles

The database architecture follows these principles:

- Single source of truth
- Polyglot persistence
- Service-owned data
- No shared writable databases
- Encryption at rest
- Backup by default
- Auditable changes
- AI-ready storage
- Scalable growth

---

# Storage Technologies

SkillSphere uses multiple storage technologies.

---

## PostgreSQL

Purpose:

Primary transactional database.

Stores:

- Participants
- Organizations
- Projects
- Teams
- Workspaces
- Tasks
- Marketplace
- Learning
- Permissions
- Audit metadata

Characteristics:

- ACID compliance
- Strong consistency
- Relational integrity
- Complex querying

PostgreSQL is the authoritative business database.

---

## Redis

Purpose:

High-speed temporary storage.

Stores:

- Cache
- Sessions
- Rate limiting
- Temporary tokens
- Background job metadata
- Frequently accessed data

Redis should never become the authoritative source of business information.

---

## Vector Database

Purpose:

Semantic search and AI retrieval.

Stores:

- Embeddings
- Knowledge vectors
- Documentation vectors
- Innovation vectors
- Workspace embeddings

Used by:

- AI Intelligence Service
- Search Service

The vector database contains searchable representations—not the authoritative business records.

---

## Object Storage

Purpose:

Large binary assets.

Stores:

- Documents
- Images
- Videos
- Portfolios
- Deliverables
- Attachments
- AI-generated artifacts

Business metadata remains in PostgreSQL.

---

## Search Index

Purpose:

Fast discovery.

Indexes:

- Participants
- Organizations
- Projects
- Products
- Innovation proposals

The search index is derived from authoritative data.

It may be rebuilt at any time.

---

# Database Ownership

Every service owns its data.

| Service | Primary Storage |
|----------|-----------------|
| Identity Service | PostgreSQL |
| Organization Service | PostgreSQL |
| Innovation Service | PostgreSQL |
| Team Service | PostgreSQL |
| Project Service | PostgreSQL |
| Workspace Service | PostgreSQL + Object Storage |
| Contribution Service | PostgreSQL |
| Marketplace Service | PostgreSQL |
| Learning Service | PostgreSQL |
| Trust Service | PostgreSQL |
| Notification Service | PostgreSQL + Redis |
| Analytics Service | PostgreSQL (aggregated) |
| Search Service | Search Index |
| AI Intelligence Service | Vector Database |

Only the owning service may modify its authoritative records.

---

# Data Classification

SkillSphere manages several categories of information.

## Transactional Data

Examples:

- Participants
- Organizations
- Projects
- Tasks
- Teams

Storage:

PostgreSQL

---

## AI Data

Examples:

- Embeddings
- Semantic indexes
- Context vectors

Storage:

Vector Database

---

## Binary Assets

Examples:

- Images
- Documents
- Videos
- Deliverables

Storage:

Object Storage

---

## Cached Data

Examples:

- Sessions
- Frequently requested queries
- Temporary state

Storage:

Redis

---

## Search Data

Examples:

- Indexed documents
- Indexed projects
- Indexed participants

Storage:

Search Index

---

# Data Relationships

Business relationships remain within service boundaries whenever possible.

Cross-service relationships should occur through identifiers rather than direct database joins.

Example:

Project

↓

OwnerParticipantId

↓

Identity Service

Instead of sharing tables, services exchange identifiers.

---

# Transaction Strategy

Within a single service:

- ACID transactions

Across services:

- Event-driven consistency

Distributed transactions should be avoided whenever possible.

---

# Read and Write Patterns

Write Operations

Always handled by the owning service.

Read Operations

May be served by:

- Owning service
- Read models
- Search indexes
- Analytics projections
- Cache

Read optimization should never compromise authoritative ownership.

---

# AI Storage

AI-specific storage includes:

- Embeddings
- Prompt templates
- Vector indexes
- Knowledge chunks
- Similarity metadata

AI outputs should never overwrite authoritative business records.

---

# Backup Strategy

Every authoritative database should support:

- Automated backups
- Point-in-time recovery
- Cross-region backup
- Backup validation
- Recovery testing

Backups should be treated as part of production architecture.

---

# Disaster Recovery

Recovery objectives should include:

- Minimal data loss
- Rapid recovery
- Verified restoration
- Infrastructure automation

Recovery procedures should be tested regularly.

---

# Data Retention

Different information follows different retention policies.

Examples:

- Audit logs
- Deleted workspaces
- AI conversations
- Analytics history
- Notification history

Retention policies should comply with legal and business requirements.

---

# Data Security

Every storage technology should enforce:

- Encryption at rest
- Encryption in transit
- Role-based access
- Least privilege
- Audit logging
- Secret management

Security is mandatory regardless of storage type.

---

# Scalability

The architecture should support:

- Read replicas
- Horizontal scaling where applicable
- Partitioning
- Archival
- Independent storage evolution

Storage should scale according to workload rather than platform size.

---

# Relationship to Other Documents

This document expands:

- Service Architecture
- Data Flow Architecture
- API Architecture

It provides the storage foundation for:

- AI System Architecture
- Deployment Architecture
- Scalability Strategy
- Security Architecture

---

# Long-Term Vision

As SkillSphere grows globally, storage systems should evolve independently while maintaining consistent ownership and governance.

New storage technologies may be introduced when justified by clear business or technical requirements.

The architecture values stability, clarity, and adaptability over unnecessary standardization.

---

# Conclusion

The Database Architecture provides the persistent foundation of the SkillSphere ecosystem.

By combining strong transactional storage, AI-oriented vector storage, high-performance caching, object storage, and specialized indexing, the platform ensures that every category of information is stored in the technology best suited to its purpose.

Well-designed storage enables trustworthy systems, intelligent experiences, and sustainable growth.