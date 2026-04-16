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
