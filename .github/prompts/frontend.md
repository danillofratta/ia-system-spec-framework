Read and use these files as the source of truth:

Global:
- .ai/global/architecture/frontend-solution-structure.md
- .ai/global/instructions/global.instructions.md
- .ai/global/instructions/generation-targets.instructions.md

Feature:
- .ai/features/tag/ui-specs/tag-list.ui-spec.yaml
- .ai/features/tag/ui-specs/create-tag.ui-spec.yaml
- .ai/features/tag/ui-specs/edit-tag.ui-spec.yaml
- .ai/features/tag/contracts/tag-api-contracts.md
- .ai/features/tag/skims/module-skim.md
- .ai/features/tag/instructions/tag.instructions.md

Task:
Propose the minimum frontend file structure for this feature inside `src/frontend/ontime-app/` and then implement it.

Constraints:
- Use TypeScript
- Use Angular
- Use Ionic Angular components
- Create the Angular/Ionic app when the spec requests scaffolding
- Follow feature-first structure
- Put feature code under `src/app/features/tag`
- Keep HTTP calls in services
- Do not invent business rules
