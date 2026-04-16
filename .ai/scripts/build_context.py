#!/usr/bin/env python3
"""
Builds a Markdown context bundle from global and feature-specific AI files.

Examples:
    python .ai/scripts/build_context.py \
      --feature tag \
      --spec create-tag.spec.yaml \
      --out .ai/context-bundles/tag-create-tag.bundle.md

    python .ai/scripts/build_context.py \
      --feature calendar-event \
      --spec create-event.spec.yaml \
      --ui-spec edit-event.ui-spec.yaml \
      --out .ai/context-bundles/event-edit.bundle.md
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable


GLOBAL_DEFAULTS = [
    ".ai/global/architecture/architecture-rules.md",
    ".ai/global/architecture/backend-solution-structure.md",
    ".ai/global/architecture/layering-rules.md",
    ".ai/global/architecture/naming-conventions.md",
    ".ai/global/instructions/global.instructions.md",
    ".ai/global/instructions/generation-targets.instructions.md",
    ".ai/global/glossary/domain-glossary.md",
    ".ai/global/anti-patterns/anti-patterns.md",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def add_section(parts: list[str], title: str, path: Path, repo_root: Path) -> None:
    rel = path.relative_to(repo_root).as_posix()
    parts.append(f"## File: `{rel}`\n")
    suffix = path.suffix.lower()
    content = read_text(path)

    if suffix in {".yaml", ".yml"}:
        parts.append("```yaml")
        parts.append(content)
        parts.append("```")
    elif suffix == ".json":
        parts.append("```json")
        parts.append(content)
        parts.append("```")
    elif suffix == ".py":
        parts.append("```python")
        parts.append(content)
        parts.append("```")
    else:
        parts.append(content)
    parts.append("")


def resolve_optional_file(base_dir: Path, subfolder: str, filename: str | None) -> Path | None:
    if not filename:
        return None
    candidate = base_dir / subfolder / filename
    return candidate if candidate.exists() else None


def collect_feature_files(repo_root: Path, feature: str, spec: str, ui_spec: str | None) -> list[Path]:
    feature_root = repo_root / ".ai" / "features" / feature
    if not feature_root.exists():
        raise FileNotFoundError(f"Feature not found: {feature_root}")

    required = []
    spec_path = feature_root / "specs" / spec
    if not spec_path.exists():
        raise FileNotFoundError(f"Spec not found: {spec_path}")
    required.append(spec_path)

    ui_spec_path = resolve_optional_file(feature_root, "ui-specs", ui_spec)
    if ui_spec and ui_spec_path is None:
        raise FileNotFoundError(f"UI spec not found: {feature_root / 'ui-specs' / ui_spec}")
    if ui_spec_path:
        required.append(ui_spec_path)

    # Helpful defaults: first matching file if present
    optional_candidates = [
        feature_root / "skims" / "module-skim.md",
        *sorted((feature_root / "instructions").glob("*.md")),
        *sorted((feature_root / "contracts").glob("*.md")),
        *sorted((feature_root / "examples").glob("*.yaml")),
        *sorted((feature_root / "examples").glob("*.yml")),
        *sorted((feature_root / "state-models").glob("*.md")),
        *sorted((feature_root / "events").glob("*.md")),
        *sorted((feature_root / "decisions").glob("*.md")),
    ]

    seen = set(p.resolve() for p in required)
    for path in optional_candidates:
        if path.exists() and path.resolve() not in seen:
            required.append(path)
            seen.add(path.resolve())

    return required


def collect_global_files(repo_root: Path, extras: Iterable[str]) -> list[Path]:
    files = []
    for rel in list(GLOBAL_DEFAULTS) + list(extras):
        path = repo_root / rel
        if not path.exists():
            raise FileNotFoundError(f"Global file not found: {path}")
        files.append(path)
    return files


def build_bundle(repo_root: Path, feature: str, spec: str, ui_spec: str | None, extra_globals: list[str]) -> str:
    parts: list[str] = []
    parts.append(f"# Context Bundle — Feature `{feature}`")
    parts.append("")
    parts.append("Use the following files as the source of truth for AI-assisted generation and review.")
    parts.append("")

    parts.append("## Suggested Copilot Prompt")
    parts.append("")
    parts.append("```text")
    parts.append("Read and use these files as the source of truth.")
    parts.append("")
    parts.append("Task:")
    parts.append("1. Propose the minimum file structure.")
    parts.append("2. Then implement the feature following the specs and architecture.")
    parts.append("")
    parts.append("Constraints:")
    parts.append("- Do not invent business rules.")
    parts.append("- Keep layers separated.")
    parts.append("- Keep naming consistent with specs.")
    parts.append("```")
    parts.append("")

    parts.append("# Global Context")
    parts.append("")
    for path in collect_global_files(repo_root, extra_globals):
        add_section(parts, "Global", path, repo_root)

    parts.append("# Feature Context")
    parts.append("")
    for path in collect_feature_files(repo_root, feature, spec, ui_spec):
        add_section(parts, "Feature", path, repo_root)

    return "\n".join(parts).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a Markdown context bundle for Copilot or another AI assistant.")
    parser.add_argument("--feature", required=True, help="Feature folder name under .ai/features")
    parser.add_argument("--spec", required=True, help="Spec filename inside .ai/features/<feature>/specs")
    parser.add_argument("--ui-spec", default=None, help="Optional UI spec filename inside .ai/features/<feature>/ui-specs")
    parser.add_argument("--out", required=True, help="Output Markdown bundle path")
    parser.add_argument(
        "--global-file",
        action="append",
        default=[],
        help="Optional extra global file relative path. Can be repeated.",
    )
    args = parser.parse_args()

    repo_root = Path.cwd()
    bundle = build_bundle(
        repo_root=repo_root,
        feature=args.feature,
        spec=args.spec,
        ui_spec=args.ui_spec,
        extra_globals=args.global_file,
    )

    out_path = repo_root / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(bundle, encoding="utf-8")
    print(f"Bundle written to: {out_path}")


if __name__ == "__main__":
    main()
