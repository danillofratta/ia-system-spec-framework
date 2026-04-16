# Tag feature example

This example shows how to use the framework for a small feature.

## Goal

Implement a `tag` feature using a structured backend spec and an optional UI spec.

## Source files

- `.ai/features/tag/specs/create-tag.spec.yaml`
- `.ai/features/tag/ui-specs/create-tag.ui-spec.yaml`
- `.ai/features/tag/examples/create-tag.examples.yaml`

## Build the bundle

```bash
python .ai/scripts/build_context.py \
  --feature tag \
  --spec create-tag.spec.yaml \
  --ui-spec create-tag.ui-spec.yaml \
  --out .ai/context-bundles/tag-create-tag-full.bundle.md
```

## Expected targets

- Backend: `src/backend/`
- Frontend: `src/frontend/`
- Tests: `tests/`

## Suggested AI prompt

```text
Read and use the generated bundle as the source of truth.
First propose the minimum file structure.
Then implement the feature without inventing business rules.
```
