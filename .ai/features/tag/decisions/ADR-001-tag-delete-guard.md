# ADR-001 Tag Delete Guard

## Context
Deleting a tag linked to events would break relationships.

## Decision
A tag can only be deleted if it is not linked to any event.
