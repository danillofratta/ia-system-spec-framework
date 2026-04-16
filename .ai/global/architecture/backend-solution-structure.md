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
