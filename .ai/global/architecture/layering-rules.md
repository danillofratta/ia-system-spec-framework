# Layering Rules

- Domain must not depend on Infrastructure
- Controllers call MediatR or application services only
- Infrastructure implements repositories and external integrations
- Frontend pages should not contain HTTP details
- Mapping belongs to dedicated mappers or profiles
