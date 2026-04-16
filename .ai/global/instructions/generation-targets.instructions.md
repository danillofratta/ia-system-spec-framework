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
