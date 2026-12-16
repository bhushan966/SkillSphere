# SkillSphere

# Naming Conventions

**Document ID:** ENG-013
**Version:** 1.0
**Status:** Draft
**Last Updated:** July 2026

---

# Purpose

The Naming Conventions define a consistent language for naming software artifacts across the SkillSphere platform.

The objective is to improve readability, discoverability, maintainability, collaboration, and architectural consistency by ensuring that every engineer follows the same naming principles.

These conventions apply to source code, APIs, databases, infrastructure, AI systems, documentation, and operational resources.

---

# Philosophy

Names communicate intent.

A good name should explain:

- What it represents
- Why it exists
- How it should be used

Developers should understand a component's purpose before reading its implementation.

---

# General Principles

Names should be:

- Descriptive
- Consistent
- Concise
- Unambiguous
- Business-oriented
- Easy to pronounce
- Easy to search

Avoid unnecessary abbreviations.

---

# Repository Names

Repositories should use:

lowercase-with-hyphens

Examples:

- skillsphere-frontend
- skillsphere-backend
- skillsphere-ai-platform
- skillsphere-auth-service
- skillsphere-docs

Repository names should describe platform capabilities.

---

# Service Names

Services should represent business domains.

Examples:

- Identity Service
- Participant Service
- Project Service
- Innovation Service
- Workspace Service
- Notification Service
- AI Platform

Avoid technical names such as:

- DataService
- UtilsService
- CommonService

Business capability should determine service identity.

---

# API Endpoints

Use:

- lowercase
- plural resources
- hyphen-separated words

Examples:

/participants

/projects

/innovation-proposals

/workspaces

/project-members

Avoid verbs in resource paths.

---

# Database Tables

Use:

- snake_case
- plural nouns

Examples:

participants

projects

innovation_proposals

workspace_messages

organization_members

Tables represent collections of business entities.

---

# Database Columns

Use:

snake_case

Examples:

created_at

updated_at

participant_id

project_status

last_login_at

Boolean fields should clearly indicate true/false meaning.

Examples:

is_active

is_verified

is_public

---

# Primary Keys

Use:

id

Foreign keys:

participant_id

project_id

workspace_id

organization_id

Relationship names should remain consistent across all services.

---

# Classes

Use:

PascalCase

Examples:

ParticipantService

ProjectRepository

WorkspaceController

InnovationProposal

RecommendationEngine

Class names should represent responsibilities.

---

# Interfaces

Use descriptive names.

Examples:

ProjectRepository

NotificationProvider

AuthenticationService

Avoid unnecessary prefixes unless required by language conventions.

---

# Methods

Use:

camelCase

Examples:

createProject()

submitProposal()

generateRecommendations()

archiveWorkspace()

Method names should begin with a verb.

---

# Variables

Use:

camelCase

Examples:

participantProfile

workspaceMembers

projectDeadline

retrievalContext

Avoid single-character variable names except for limited loop scopes.

---

# Constants

Use:

UPPER_SNAKE_CASE

Examples:

MAX_TEAM_SIZE

DEFAULT_TIMEOUT

API_VERSION

MAX_PROMPT_TOKENS

Constants should clearly communicate fixed values.

---

# Enumerations

Enum names:

PascalCase

Values:

UPPER_SNAKE_CASE

Example:

ProjectStatus

ACTIVE

ARCHIVED

COMPLETED

DRAFT

---

# Events

Business events should use:

Past tense

Examples:

ProjectCreated

TeamFormed

ParticipantRegistered

WorkspaceArchived

ProposalApproved

Events represent completed business facts.

---

# Message Queues

Use:

kebab-case

Examples:

notification-queue

email-queue

ai-processing-queue

audit-log-queue

Queue names should describe their responsibility.

---

# Topics

Use:

domain.action

Examples:

project.created

workspace.updated

participant.joined

proposal.approved

Topics should remain stable over time.

---

# Environment Variables

Use:

UPPER_SNAKE_CASE

Examples:

DATABASE_URL

JWT_SECRET

AI_PROVIDER

REDIS_HOST

MAX_UPLOAD_SIZE

Names should clearly describe configuration.

---

# Configuration Files

Examples:

docker-compose.yml

.env.example

requirements.txt

pyproject.toml

Configuration names should follow ecosystem standards where applicable.

---

# AI Prompts

Every production prompt should include:

- Identifier
- Purpose
- Version

Examples:

PROMPT_PROJECT_SUMMARY_V1

PROMPT_TEAM_MATCHING_V2

PROMPT_PROPOSAL_REVIEW_V1

Prompt names should remain stable across revisions.

---

# AI Models

Model aliases should describe capability rather than vendor.

Examples:

general_reasoning

semantic_embedding

document_summarization

code_assistant

The AI Platform maps aliases to specific providers.

---

# Feature Flags

Use:

feature.<capability>

Examples:

feature.ai-review

feature.workspace-chat

feature.project-insights

Feature flags should communicate business functionality.

---

# Test Names

Tests should describe expected behavior.

Examples:

shouldCreateProject()

shouldRejectUnauthorizedRequest()

shouldRecommendQualifiedParticipants()

Test names should read as executable specifications.

---

# Documentation Files

Use:

UPPERCASE-ID_Title.md

Examples:

ENG-001_Coding_Standards.md

SYS-004_Event_Architecture.md

ARC-002_Platform_Architecture.md

Document identifiers remain immutable.

---

# Logging Fields

Recommended names:

request_id

correlation_id

participant_id

organization_id

service_name

operation

duration_ms

status

Consistent logging improves observability.

---

# Metrics

Use descriptive metric names.

Examples:

api_requests_total

ai_response_latency_ms

workspace_creation_total

active_participants

Metrics should remain stable for dashboards.

---

# Governance

Before introducing a new name, verify:

- Is it descriptive?
- Does it follow platform conventions?
- Is it business-oriented?
- Is it searchable?
- Is it consistent with existing terminology?

Naming decisions should prioritize long-term clarity over short-term convenience.

---

# Relationship to Other Documents

This document complements:

- Coding Standards
- API Design Standards
- Database Standards
- Documentation Standards
- Backend Development Standards

Together they establish a shared engineering language across SkillSphere.

---

# Long-Term Vision

As SkillSphere grows into a global engineering organization, consistent naming should allow engineers from different teams to immediately understand repositories, services, APIs, databases, events, AI components, and documentation without relying on tribal knowledge.

A common language is a foundation for scalable engineering.

---

# Conclusion

The Naming Conventions establish a unified vocabulary for the SkillSphere platform.

By emphasizing clarity, consistency, business alignment, and long-term maintainability, these conventions ensure that every engineering artifact communicates its purpose effectively and contributes to a cohesive, scalable software ecosystem.4