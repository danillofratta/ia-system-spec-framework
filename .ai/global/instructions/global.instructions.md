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
