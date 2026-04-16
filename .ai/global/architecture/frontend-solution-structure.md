# Frontend Solution Structure

All frontend code must be generated inside `src/frontend/`.

Default frontend workspace:

- `src/frontend/ontime-app/`
  - Angular/Ionic workspace root
- `src/frontend/ontime-app/src/app/core`
  - layout
  - guards
  - interceptors
  - shared services
  - app-wide models

- `src/frontend/ontime-app/src/app/features`
  - app-shell
  - calendar
  - tag
  - calendar-event

- `src/frontend/ontime-app/src/app/shared`
  - reusable UI components
  - pipes
  - directives

Required behavior:
- Create the Angular/Ionic app when it does not exist and the spec requires app scaffolding
- Generate routing and base application structure when requested in the spec
- Keep feature code under the configured `feature_root`

Rules:
- Feature pages must stay inside `features/<feature>`
- HTTP calls must stay in feature services
- Pages/components must not contain raw HTTP logic
- Routing must stay centralized
