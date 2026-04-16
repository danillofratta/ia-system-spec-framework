# Spec Schema (informal)

A core spec usually contains:
- feature
- action
- version
- summary
- input
- rules
- errors
- sideEffects (optional)
- events (optional)
- implementation (recommended)

## Recommended `implementation` block

Use this block when the AI must scaffold the application structure, not only the feature files.

```yaml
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
        references: [SampleApp.Application, SampleApp.Infrastructure, SampleApp.Infrastructure.Database, SampleApp.Contracts]
      - name: SampleApp.Application
        type: classlib
        path: src/backend/SampleApp.Application
        references: [SampleApp.Domain, SampleApp.Contracts]
      - name: SampleApp.Domain
        type: classlib
        path: src/backend/SampleApp.Domain
      - name: SampleApp.Infrastructure
        type: classlib
        path: src/backend/SampleApp.Infrastructure
        references: [SampleApp.Application, SampleApp.Domain, SampleApp.Contracts]
      - name: SampleApp.Infrastructure.Database
        type: classlib
        path: src/backend/SampleApp.Infrastructure.Database
        references: [SampleApp.Application, SampleApp.Domain, SampleApp.Infrastructure, SampleApp.Contracts]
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
```

## Semantics

- `create_solution_if_missing`: the AI must create the `.sln` and missing backend projects before implementing the feature.
- `projects.references`: the AI must wire the project references.
- `create_app_if_missing`: the AI must create the Angular/Ionic app or workspace before implementing the feature.
- `workspace_path`: required when the frontend app is expected inside `src/frontend/`.
- `feature_root`, `shared_root`, `core_root`: define where the generated Angular code must live.
