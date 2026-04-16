# Context Bundle — Feature `tag`

Use the following files as the source of truth for AI-assisted generation and review.

## Suggested Copilot Prompt

```text
Read and use these files as the source of truth.

Task:
1. Propose the minimum file structure.
2. Then implement the feature following the specs and architecture.

Constraints:
- Do not invent business rules.
- Keep layers separated.
- Keep naming consistent with specs.
```

# Global Context

## File: `.ai/global/architecture/architecture-rules.md`

# Architecture Rules

## General
- Use feature-first organization for AI assets.
- Keep global assets in `.ai/global`.
- Keep feature assets in `.ai/features/<feature>`.

## Backend
- Use dotnet c#
- Use Clean Architecture or explicit layered separation.
- Prefer CQRS with MediatR for application flows.
- Business rules belong to domain/application, never to controllers.
- Repositories encapsulate persistence access.
- Validation belongs to validators and domain rules, not controllers.

## Frontend
- Use Ionic Angular when building mobile/PWA UI.
- Use Angular Router.
- Use Reactive Forms for form pages.
- Keep HTTP calls in feature services.
- Keep shell layout logic isolated from feature logic.

## Specs
- Core spec is the source of truth for business behavior.
- UI spec derives from core spec.
- Contracts document API shapes.

## File: `.ai/global/architecture/backend-solution-structure.md`

# Backend Solution Structure

All backend code must be generated inside `src/backend/`.

Default solution structure:

- `src/backend/SampleApp.sln`
- `src/backend/SampleApp.Api`
  - controllers
  - dependency injection
  - startup composition
  - api-only concerns

- `src/backend/SampleApp.Application`
  - commands
  - queries
  - handlers
  - validators
  - DTOs
  - interfaces/abstractions
  - business use cases

- `src/backend/SampleApp.Domain`
  - entities
  - value objects
  - enums
  - domain rules
  - domain services

- `src/backend/SampleApp.Infrastructure`
  - external integrations
  - repository implementations not directly tied to EF mapping
  - messaging
  - storage adapters

- `src/backend/SampleApp.Infrastructure.Database`
  - DbContext
  - EF configurations
  - migrations
  - seed
  - database repositories

- `src/backend/SampleApp.Contracts`
  - request/response contracts shared across boundaries when needed

Required behavior:
- Create `SampleApp.sln` when it does not exist and the spec requires solution scaffolding
- Create missing projects when the spec requires project scaffolding
- Add all projects to the solution
- Add project references exactly as declared in the spec

Rules:
- Controllers must stay in Api
- Handlers must stay in Application
- Entities must stay in Domain
- EF Core mappings and DbContext must stay in Infrastructure.Database
- Repositories interfaces must stay in Application or Domain abstractions
- Repository implementations must stay in Infrastructure or Infrastructure.Database

## File: `.ai/global/architecture/layering-rules.md`

# Layering Rules

- Domain must not depend on Infrastructure
- Controllers call MediatR or application services only
- Infrastructure implements repositories and external integrations
- Frontend pages should not contain HTTP details
- Mapping belongs to dedicated mappers or profiles

## File: `.ai/global/architecture/naming-conventions.md`

# Naming Conventions

## Backend
- Commands: `CreateXCommand`
- Queries: `GetXQuery`
- DTOs: `XDto`
- Validators: `XValidator`
- Repositories: `IXRepository` / `XRepository`

## Frontend
- Pages: `x.page.ts`
- Services: `x-api.service.ts`
- Models: `x.model.ts`
- Requests: `create-x-request.model.ts`

## Files
- Prefer kebab-case folders
- Prefer explicit names over abbreviations

## File: `.ai/global/instructions/global.instructions.md`

# Global Instructions

- Follow specs strictly
- Never move business rules to controllers or pages
- Use contracts as source of request/response shapes
- Prefer explicit result and error handling
- Keep global docs generic and reusable

# Language Enforcement

## Backend

- Must be generated in C#
- Must target .NET 8
- Must use ASP.NET Core
- Must use MediatR for CQRS

## Frontend

- Must be generated in TypeScript
- Must use Angular
- Must use Ionic components

## Rules

- Never generate Node.js backend
- Never generate Java/Spring
- Never generate React (unless explicitly requested)

## File: `.ai/global/instructions/generation-targets.instructions.md`

# Generation Targets

When generating backend code:
- always write code into `src/backend/`
- if the spec says `create_solution_if_missing: true`, create the solution first
- create missing backend projects before implementing the feature
- add every generated backend project to the `.sln`
- add the project references declared in the spec
- follow the separated project structure:
  - Api
  - Application
  - Domain
  - Infrastructure
  - Infrastructure.Database
  - Contracts

When generating frontend code:
- always write code into `src/frontend/`
- if the spec says `create_app_if_missing: true`, create the frontend app/workspace first
- if the spec provides `workspace_path`, generate the app exactly there
- prefer Angular + Ionic when `framework: angular-ionic`
- follow Ionic Angular feature-first structure
- place feature files inside the configured `feature_root`

Never generate backend code in `.ai/`
Never generate frontend code in `.ai/`
`.ai/` is context only
`src/` is implementation only

## File: `.ai/global/glossary/domain-glossary.md`

# Domain Glossary

## Calendar
A container of events.

## Tag
A reusable label that can be linked to events.

## Calendar Event
A scheduled item belonging to exactly one calendar.

## Calendar Event Tag
A join relation linking one event to one tag.

## Core Spec
Business and system behavior specification.

## UI Spec
Screen and interaction behavior specification.

## Explicit Input
A value directly provided by the user and not inferred from defaults.

## File: `.ai/global/anti-patterns/anti-patterns.md`

# Anti-patterns

- Putting business rules in controllers
- Letting UI be the source of truth
- Inventing rules not present in specs
- Mixing feature docs into `.github`
- Duplicating business rules inconsistently across front and back
- Letting AI decide domain behavior

# Feature Context

## File: `.ai/features/tag/specs/create-tag.spec.yaml`

```yaml
feature: tag
action: create
version: 1.1.0

summary: >
  Creates a reusable tag.

implementation:
  backend:
    enabled: true
    language: csharp
    framework: dotnet8
    create_solution_if_missing: true
    solution_path: src/backend/SampleApp.sln
    solution_name: SampleApp
    root_namespace: SampleApp
    projects:
      - name: SampleApp.Api
        type: webapi
        path: src/backend/SampleApp.Api
        references:
          - SampleApp.Application
          - SampleApp.Infrastructure
          - SampleApp.Infrastructure.Database
          - SampleApp.Contracts
      - name: SampleApp.Application
        type: classlib
        path: src/backend/SampleApp.Application
        references:
          - SampleApp.Domain
          - SampleApp.Contracts
      - name: SampleApp.Domain
        type: classlib
        path: src/backend/SampleApp.Domain
      - name: SampleApp.Infrastructure
        type: classlib
        path: src/backend/SampleApp.Infrastructure
        references:
          - SampleApp.Application
          - SampleApp.Domain
          - SampleApp.Contracts
      - name: SampleApp.Infrastructure.Database
        type: classlib
        path: src/backend/SampleApp.Infrastructure.Database
        references:
          - SampleApp.Application
          - SampleApp.Domain
          - SampleApp.Infrastructure
          - SampleApp.Contracts
      - name: SampleApp.Contracts
        type: classlib
        path: src/backend/SampleApp.Contracts
  frontend:
    enabled: true
    language: typescript
    framework: angular-ionic
    create_app_if_missing: true
    workspace_path: src/frontend/ontime-app
    app_name: ontime-app
    package_manager: npm
    routing: true
    style: scss
    feature_root: src/frontend/ontime-app/src/app/features
    shared_root: src/frontend/ontime-app/src/app/shared
    core_root: src/frontend/ontime-app/src/app/core

input:
  name: string
  color: string?
  description: string?
  isActive: bool?

rules:
  - tag name is required
  - tag name max length is 60
  - tag name must be unique
  - color is optional
  - color must be hex when informed

errors:
  - INVALID_NAME
  - NAME_TOO_LONG
  - DUPLICATE_TAG_NAME
  - INVALID_COLOR
```

## File: `.ai/features/tag/ui-specs/create-tag.ui-spec.yaml`

```yaml
feature: create-tag-ui
version: 1.0.0

screen:
  name: CreateTagPage
  route: /app/tags/new
  platform: ionic-angular

fields:
  name:
    type: text
    required: true
    maxLength: 60
  color:
    type: color
  description:
    type: textarea
    maxLength: 200
  isActive:
    type: toggle
    default: true

api:
  submit:
    method: POST
    path: /api/tags
```

## File: `.ai/features/tag/skims/module-skim.md`

# Tag Module - Skim

Purpose:
- Manage reusable labels for events.

Responsibilities:
- list tags
- create tag
- update tag
- delete tag safely

Important rules:
- names are unique
- invalid hex colors must be rejected
- linked tags cannot be deleted

## File: `.ai/features/tag/instructions/tag.instructions.md`

# Tag Instructions

- Treat Tag as a separate feature
- Enforce color validation in backend
- Use paged list endpoints
- UI must support search and next/previous pagination

## File: `.ai/features/tag/contracts/tag-api-contracts.md`

# Tag API Contracts

## GET /api/tags
Returns paged result.

## GET /api/tags/{id}
Returns one tag.

## POST /api/tags
Creates a tag.

## PUT /api/tags/{id}
Updates a tag.

## DELETE /api/tags/{id}
Deletes a tag if not linked to events.

## File: `.ai/features/tag/examples/create-tag.examples.yaml`

```yaml
examples:
  - name: create_success
    input:
      name: "Urgent"
      color: "#ff0000"
    expected:
      success: true

  - name: invalid_color
    input:
      name: "Urgent"
      color: "red"
    expected:
      success: false
      code: "INVALID_COLOR"
```

## File: `.ai/features/tag/examples/delete-tag.examples.yaml`

```yaml
examples:
  - name: delete_fails_when_tag_is_in_use
    input:
      id: "33333333-3333-3333-3333-333333333333"
    setup:
      linkedEvents: 1
    expected:
      success: false
      code: "TAG_IN_USE"
```

## File: `.ai/features/tag/state-models/tag-state.md`

# Tag State Model

- active
- inactive

## File: `.ai/features/tag/events/tag-events.md`

# Tag Domain Events

- tag.created
- tag.updated
- tag.deleted

## File: `.ai/features/tag/decisions/ADR-001-tag-delete-guard.md`

# ADR-001 Tag Delete Guard

## Context
Deleting a tag linked to events would break relationships.

## Decision
A tag can only be deleted if it is not linked to any event.
