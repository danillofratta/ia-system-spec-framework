Read and use these files as the source of truth:

Global:
- .ai/global/architecture/architecture-rules.md
- .ai/global/architecture/layering-rules.md
- .ai/global/architecture/backend-solution-structure.md
- .ai/global/instructions/global.instructions.md
- .ai/global/instructions/generation-targets.instructions.md

Feature:
- .ai/features/tag/specs/create-tag.spec.yaml
- .ai/features/tag/skims/module-skim.md
- .ai/features/tag/instructions/tag.instructions.md
- .ai/features/tag/examples/create-tag.examples.yaml
- .ai/features/tag/contracts/tag-api-contracts.md

Task:
Propose the minimum backend file structure for this feature inside `src/backend/` and then implement it.

Constraints:
- Use C# and .NET 8
- Use ASP.NET Core Web API
- Use MediatR for CQRS
- Follow Clean Architecture
- Create the solution and missing projects when the spec requests scaffolding
- Wire the declared project references
- Use separate projects:
  - SampleApp.Api
  - SampleApp.Application
  - SampleApp.Domain
  - SampleApp.Infrastructure
  - SampleApp.Infrastructure.Database
  - SampleApp.Contracts
- Do not invent business rules
- Keep controllers in Api
- Keep handlers in Application
- Keep entities in Domain
- Keep DbContext and EF mapping in Infrastructure.Database
