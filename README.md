# ia-system-spec-framework

A feature-first, AI-driven framework for designing systems with structured specs, reusable context, and generation-ready prompts.

This repository helps you move from **idea -> spec -> context bundle -> implementation** in a predictable way.

## Why this project exists

Modern applications usually require more than code generation alone. They need:

- architecture rules that stay consistent
- feature-level specs that guide implementation
- backend and frontend alignment from the start
- reusable context for AI assistants such as Copilot and ChatGPT
- a scalable structure for SaaS, modular monoliths, or microservices

This framework organizes those pieces into one practical workflow.

## Core concepts

- **Feature-first organization**: each feature owns its specs, instructions, examples, contracts, state models, events, and decisions.
- **System-driven specs**: implementation starts from explicit structured specs instead of ad-hoc prompts.
- **AI context bundling**: relevant files are consolidated into a single markdown bundle for AI-assisted generation.
- **Generation targets**: backend and frontend code are generated into dedicated folders instead of mixing specs with source code.

## Repository structure

```text
.ai/
  global/
    architecture/
    instructions/
    glossary/
    schemas/
    templates/
    skims/
    checklists/
    anti-patterns/
    decisions/
  features/
    <feature>/
      specs/
      ui-specs/
      skims/
      instructions/
      examples/
      prompts/
      contracts/
      state-models/
      events/
      decisions/
  context-bundles/
  scripts/

.github/
  instructions/
  prompts/
  copilot-instructions.md

docs/
examples/
src/
tests/
```

## Generation targets

- Backend code: `src/backend/`
- Frontend code: `src/frontend/`
- Tests: `tests/backend/` and `tests/frontend/`
- AI specs and design context stay under `.ai/`

## Recommended workflow

1. Define or refine a feature spec in `.ai/features/<feature>/specs/`
2. Add examples, contracts, state models, and decisions for that feature
3. Build a context bundle with `.ai/scripts/build_context.py`
4. Paste the bundle into Copilot or another AI assistant
5. Ask for the minimum structure first
6. Generate the implementation in small, reviewable batches
7. Validate against spec, checklist, and anti-patterns

## Build a context bundle

Backend-oriented bundle:

```bash
python .ai/scripts/build_context.py \
  --feature tag \
  --spec create-tag.spec.yaml \
  --out .ai/context-bundles/tag-create-tag.bundle.md
```

Bundle including UI context:

```bash
python .ai/scripts/build_context.py \
  --feature tag \
  --spec create-tag.spec.yaml \
  --ui-spec create-tag.ui-spec.yaml \
  --out .ai/context-bundles/tag-create-tag-full.bundle.md
```

## Example prompt for Copilot or ChatGPT

```text
Read and use this bundle as the source of truth:

.ai/context-bundles/tag-create-tag.bundle.md

Task:
1. Propose the minimum file structure.
2. Implement the feature following the specs and architecture rules.
3. Do not invent business rules.
4. Keep layers separated.
5. Keep naming consistent with the spec.
```

## Included example

See `examples/tag-feature/` for a small example showing:

- a feature spec
- a UI spec
- an example bundle command
- the expected generation targets

## Suggested use cases

This framework is a strong fit for teams or solo builders working with:

- .NET backends with layered architecture
- Angular, Ionic, Blazor, or Next.js frontends
- DDD and CQRS-based systems
- multi-tenant SaaS products
- event-driven or modular architectures

## Roadmap

- [ ] richer .NET solution scaffolding templates
- [ ] Angular and Ionic app scaffolding guidance
- [ ] microservice-oriented spec templates
- [ ] event-driven starter templates
- [ ] multi-tenant SaaS blueprints
- [ ] CI validation for specs and bundles

## Publishing tips

When sharing this repository publicly, highlight the workflow visually:

`Spec -> Context Bundle -> AI Assistant -> Code`

A simple diagram or screenshot of the `.ai/` structure makes the value much easier to understand.

## License

MIT
