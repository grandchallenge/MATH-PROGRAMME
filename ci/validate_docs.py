#!/usr/bin/env python3
"""Validate public documentation navigation, authority, and coverage contracts."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

import yaml

from validate_documentary_visual_pedagogy import visual_pedagogy_errors

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

REQUIRED_REPOSITORY_DOCS = {
    "ARCHITECTURE_OVERVIEW.md",
    "CERTIFICATION_LADDER.md",
    "CLAIM_LEDGER_STANDARD.md",
    "CLASSIFICATION_DISCOVERY_STANDARD.md",
    "DOMAIN_01_UNION_CLOSED_MASTER_PLAN.md",
    "DOMAIN_02_NAVIER_STOKES_CRITICAL_INTEGRABILITY_MASTER_PLAN.md",
    "DOMAIN_03_HODGE_CONJECTURE_MASTER_PLAN.md",
    "DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md",
    "DOMAIN_05_POINCARE_RECONSTRUCTION_MASTER_PLAN.md",
    "DOMAIN_REGISTRY.yaml",
    "FILE_MANIFEST.md",
    "GOVERNANCE.md",
    "GRAND_CHALLENGE_PEDAGOGY_STANDARD.md",
    "GRAND_CHALLENGE_WORK_PACKAGE_STANDARD.md",
    "HANDOFF_STANDARD.md",
    "MATHCERT_SPEC.md",
    "MATHFORGE_SPEC.md",
    "MATHSOLVE_SPEC.md",
    "PNP-WP00-source-definition-equivalence-audit.md",
    "RH-WP00-source-normalization-equivalence-audit.md",
    "THURSTONIAN_ETHOS.md",
    "WP01_UNION_CLOSED_STATUS_SPINE.md",
    "WP02_UNION_CLOSED_LEAN_HANDOFF.md",
    "YM-WP00-source-normalization-equivalence-audit.md",
}

GOVERNED_ROOT_WP00_MARKERS = (
    "**Artifact ID:**",
    "**Challenge:**",
    "**Claim class:** `SOURCE-NORMALIZED / NON-SOLUTION ARTIFACT`",
)
REQUIRED_STATUS_TERMS = {
    "Claim and support status",
    "Artifact lifecycle status",
    "Campaign disposition",
    "MATH-PROGRAMME",
}


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0] == "---":
        for index, line in enumerate(lines[1:], 1):
            if line == "---":
                return "\n".join(lines[index + 1 :])
    return text


def without_fenced_blocks(text: str) -> str:
    output: list[str] = []
    in_fence = False
    fence_marker = ""
    for line in text.splitlines():
        marker = line[:3]
        if marker in {"```", "~~~"}:
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
            continue
        if not in_fence:
            output.append(line)
    return "\n".join(output)


# A compact menu is paired with explicit, validated reference indexes.
REFERENCE_INDEXES = (
    "archives/research.md",
    "archives/results.md",
    "archives/methods.md",
    "archives/publications.md",
    "archives/governance.md",
)

REQUIRED_PUBLIC_ENTRIES = {
    "index.md", "CURRENT_WORK.md", "SHOWCASE.md", "MILLENNIUM_PRIZE_STATUS.md",
    "PROGRAMME_ATLAS.md", "GRAND_CHALLENGE_READER_GUIDE.md",
    "documentaries/index.md", "domains/index.md", "erdos/index.md",
    "REFERENCE_LIBRARY.md", *REFERENCE_INDEXES,
}


def nav_leaves(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [path for entry in value for path in nav_leaves(entry)]
    if isinstance(value, dict):
        return [path for entry in value.values() for path in nav_leaves(entry)]
    return []


def nav_documents() -> set[str]:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    return set(nav_leaves(config["nav"]))


def curated_navigation_errors(nav: set[str], docs: set[str]) -> list[str]:
    errors: list[str] = []
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    sections = config["nav"]
    pages = nav_leaves(sections)
    if [next(iter(s)) for s in sections] != ["Home", "Developments", "Research", "Mathematical Library", "About", "Reference"]:
        errors.append("mkdocs.yml: curated reader navigation must contain five reader sections and secondary Reference")
    if len(pages) != len(nav):
        errors.append("mkdocs.yml: duplicate menu entries")
    if len(pages) > 55:
        errors.append("mkdocs.yml: more than 55 direct menu pages; use the reference indexes")
    for section in sections:
        if isinstance(section, dict):
            title, subtree = next(iter(section.items()))
            if len(nav_leaves(subtree)) > 12:
                errors.append(f"mkdocs.yml: {title} has too many direct pages")
    for path in sorted(REQUIRED_PUBLIC_ENTRIES - nav):
        errors.append(f"mkdocs.yml: essential reader entry missing from navigation: {path}")

    # Only links from the five governed reference indexes count as archival
    # discovery. A filename mentioned in prose or an unrelated page does not.
    archived_by: dict[str, list[str]] = {}
    for index in REFERENCE_INDEXES:
        file = DOCS / index
        if not file.is_file():
            errors.append(f"docs/{index}: missing reference index")
            continue
        for link in local_link_targets(file.read_text(encoding="utf-8")):
            target = link.split("#", 1)[0]
            resolved = (file.parent / target).resolve()
            try:
                relative = resolved.relative_to(DOCS.resolve()).as_posix()
            except ValueError:
                errors.append(f"docs/{index}: reference escapes documentation root: {target}")
                continue
            if relative == "REFERENCE_LIBRARY.md":
                continue
            if relative in nav:
                errors.append(f"docs/{index}: reference target already in main menu: {relative}")
            archived_by.setdefault(relative, []).append(index)

    for path in sorted(docs - nav - set(archived_by)):
        errors.append(f"docs/{path}: neither in curated menu nor linked from a reference index")
    for path in sorted(set(archived_by) - docs):
        errors.append(f"reference index links a missing document: docs/{path}")
    for path, indices in sorted(archived_by.items()):
        if len(indices) != 1:
            errors.append(f"docs/{path}: appears in multiple reference indexes: {indices}")
    # The archive is reachable from the visible Reference Library page.
    hub = (DOCS / "REFERENCE_LIBRARY.md").read_text(encoding="utf-8")
    for index in REFERENCE_INDEXES:
        if f"]({index})" not in hub:
            errors.append(f"Reference Library: missing route to {index}")
    return errors


# Narrow, explicit public-exposition retirement. Do not exempt arbitrary
# documents from the discoverability contract or remove historical sources.
RETIRED_PUBLIC_DOCS = frozenset({
    "campaigns/OPENMATH_2026_CHARTER.md",
    "campaigns/OPENMATH_2026_PARTICIPANT_TRIAL.md",
    "campaigns/OPENMATH_2026_RESEARCH_AGENDA.md",
    "campaigns/OPENMATH_2026_SPRINT_PROFILE.md",
    "campaigns/OPENMATH_2026_STATUS.md",
})


def retirement_errors() -> list[str]:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    expected = {"/" + p for p in RETIRED_PUBLIC_DOCS}
    actual = set(config.get("exclude_docs", "").splitlines())
    errors = []
    if actual != expected:
        errors.append("mkdocs.yml: retired public exclusions must match the exact approved paths")
    for name in sorted(RETIRED_PUBLIC_DOCS):
        if not (DOCS / name).is_file():
            errors.append(f"retired public source must remain in repository: {name}")
    return errors


def docs_documents() -> set[str]:
    return {path.relative_to(DOCS).as_posix() for path in DOCS.rglob("*.md")} - RETIRED_PUBLIC_DOCS


def rendered_h1_count(path: Path) -> int:
    text = without_fenced_blocks(strip_frontmatter(path.read_text(encoding="utf-8")))
    markdown_h1s = re.findall(r"(?m)^#\s+\S.*$", text)
    html_h1s = re.findall(r"<h1(?:\s[^>]*)?>", text, flags=re.IGNORECASE)
    return len(markdown_h1s) + len(html_h1s)


def local_link_targets(text: str) -> list[str]:
    markdown = re.findall(
        r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)\s]+\.md(?:#[^)]+)?)\)",
        text,
    )
    html = re.findall(
        r'href=["\'](?!https?://|mailto:|#)([^"\']+\.md(?:#[^"\']+)?)',
        text,
    )
    return markdown + html


def local_markdown_link_errors(path: Path) -> list[str]:
    errors: list[str] = []
    for reference in local_link_targets(path.read_text(encoding="utf-8")):
        target = reference.split("#", 1)[0]
        if not (path.parent / target).exists():
            errors.append(f"{path.relative_to(ROOT)}: missing local Markdown target {reference}")
    return errors


def duplicate_values(values: list[Any]) -> set[Any]:
    seen: set[Any] = set()
    duplicates: set[Any] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return duplicates


def governed_root_wp00_entries(root: Path = ROOT) -> set[str]:
    """Discover integrated source-normalized root WP00 campaign dossiers."""
    entries: set[str] = set()
    for path in root.glob("*-WP00-*.md"):
        text = path.read_text(encoding="utf-8")
        if all(marker in text for marker in GOVERNED_ROOT_WP00_MARKERS):
            entries.add(path.name)
    return entries


def governed_campaign_entry_errors(registry: dict[str, Any], root: Path = ROOT) -> list[str]:
    canonical_entries = {
        domain.get("canonical_entry")
        for domain in registry.get("domains", [])
        if domain.get("canonical_entry")
    }
    return [
        f"{entry}: governed root WP00 campaign is missing from DOMAIN_REGISTRY.yaml"
        for entry in sorted(governed_root_wp00_entries(root) - canonical_entries)
    ]


def domain_contract_errors(registry: dict[str, Any], nav: set[str]) -> list[str]:
    errors: list[str] = []
    domains = registry.get("domains", [])
    ids = [domain.get("domain_id") for domain in domains]
    numbers = [domain.get("programme_number") for domain in domains]
    slugs = [domain.get("slug") for domain in domains]
    campaigns = [domain.get("campaign_id") for domain in domains]

    for label, values in (
        ("domain_id", ids),
        ("programme_number", numbers),
        ("slug", slugs),
        ("campaign_id", campaigns),
    ):
        if any(value in {None, ""} for value in values):
            errors.append(f"DOMAIN_REGISTRY.yaml: every domain requires a nonempty {label}")
        for duplicate in sorted(duplicate_values(values), key=str):
            errors.append(f"DOMAIN_REGISTRY.yaml: duplicate {label}: {duplicate}")

    if not all(isinstance(number, int) for number in numbers):
        errors.append("DOMAIN_REGISTRY.yaml: programme_number values must be integers")
    elif sorted(numbers) != list(range(1, len(domains) + 1)):
        errors.append("DOMAIN_REGISTRY.yaml: programme_number values must be contiguous from 1")

    errors.extend(governed_campaign_entry_errors(registry))

    decision_index = (DOCS / "AGENT_COUNCIL_DECISION_RECORDS.md").read_text(encoding="utf-8")
    catalogue = (DOCS / "domains" / "index.md").read_text(encoding="utf-8")
    for domain in domains:
        label = domain.get("domain_id", "<unknown>")
        slug = domain.get("slug", "")
        public_page = domain.get("public_page", "")
        canonical_entry = domain.get("canonical_entry", "")
        expected_public_page = f"docs/domains/{slug}.md"
        if public_page != expected_public_page:
            errors.append(
                f"{label}: public_page must be {expected_public_page}, found {public_page!r}"
            )
        public_path = ROOT / public_page
        if not public_path.is_file():
            errors.append(f"{label}: public page is missing: {public_page}")
        nav_path = public_page.removeprefix("docs/")
        if nav_path not in nav:
            errors.append(f"{label}: public page is not in mkdocs nav: {nav_path}")
        if not (ROOT / canonical_entry).is_file():
            errors.append(f"{label}: canonical entry is missing: {canonical_entry}")
        if domain.get("campaign_id", "") not in catalogue:
            errors.append(f"docs/domains/index.md: missing campaign {domain.get('campaign_id')}")
        if public_path.is_file():
            page_text = public_path.read_text(encoding="utf-8")
            if canonical_entry not in page_text:
                errors.append(f"{public_page}: missing canonical entry reference {canonical_entry}")
            if "Claim boundary" not in page_text and "claim boundary" not in page_text:
                errors.append(f"{public_page}: missing explicit claim boundary")
        for adr in domain.get("governance_refs", []):
            matching = list((DOCS / "decisions").glob(f"{adr}_*.md"))
            if len(matching) != 1:
                errors.append(f"{label}: governance ref {adr} does not resolve uniquely")
            if adr not in decision_index:
                errors.append(f"docs/AGENT_COUNCIL_DECISION_RECORDS.md: missing {adr}")

    return errors


def authority_contract_errors() -> list[str]:
    errors: list[str] = []
    root_pedagogy = (ROOT / "GRAND_CHALLENGE_PEDAGOGY_STANDARD.md").read_text(
        encoding="utf-8"
    )
    if "docs/GRAND_CHALLENGE_PEDAGOGY_STANDARD.md" not in root_pedagogy:
        errors.append(
            "GRAND_CHALLENGE_PEDAGOGY_STANDARD.md: must point to the canonical docs standard"
        )
    if "Canonical pointer" not in root_pedagogy:
        errors.append("GRAND_CHALLENGE_PEDAGOGY_STANDARD.md: missing Canonical pointer status")

    historical = (DOCS / "INTEGRATION_AUDIT_2026_06_21.md").read_text(encoding="utf-8")
    if "Historical snapshot" not in historical:
        errors.append("docs/INTEGRATION_AUDIT_2026_06_21.md: missing historical snapshot notice")

    status_text = (DOCS / "STATUS_TAXONOMY.md").read_text(encoding="utf-8")
    for term in sorted(REQUIRED_STATUS_TERMS):
        if term not in status_text:
            errors.append(f"docs/STATUS_TAXONOMY.md: missing required term {term}")

    mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    index = (DOCS / "index.md").read_text(encoding="utf-8")
    # The editorial record is the sole date authority; the build hook
    # derives the footer rather than freezing a second edition label.
    from public_frontier_hook import load, DATE
    try:
        load()
        if re.search(r"Edition 20\d{2}\.\d{2}", mkdocs, re.I) or index.count(DATE) != 1:
            errors.append("frontier edition must be generated from the editorial record")
    except (ValueError, OSError, KeyError) as exc:
        errors.append(f"invalid public research frontier: {exc}")

    manifest = (ROOT / "FILE_MANIFEST.md").read_text(encoding="utf-8")
    if "Current governed inventory" not in manifest:
        errors.append("FILE_MANIFEST.md: missing current governed inventory status")

    promotion_register = DOCS / "CAMPAIGN_PROMOTION_REGISTER.md"
    if not promotion_register.is_file():
        errors.append("docs/CAMPAIGN_PROMOTION_REGISTER.md: current promotion register is missing")

    return errors


def validate_documents() -> list[str]:
    errors: list[str] = []
    nav = nav_documents()
    docs = docs_documents()
    errors.extend(retirement_errors())
    errors.extend(curated_navigation_errors(nav, docs))
    for document in sorted(nav - docs):
        errors.append(f"mkdocs.yml: nav target missing from docs: {document}")

    for path in sorted(DOCS.rglob("*.md")):
        count = rendered_h1_count(path)
        if count != 1:
            errors.append(f"{path.relative_to(ROOT)}: expected 1 rendered h1, found {count}")
        errors.extend(local_markdown_link_errors(path))

    repository_docs = (DOCS / "REPOSITORY_DOCS.md").read_text(encoding="utf-8")
    for document in sorted(REQUIRED_REPOSITORY_DOCS):
        if document not in repository_docs:
            errors.append(f"docs/REPOSITORY_DOCS.md: missing repository root entry {document}")

    registry = yaml.safe_load((ROOT / "DOMAIN_REGISTRY.yaml").read_text(encoding="utf-8"))
    errors.extend(domain_contract_errors(registry, nav))
    errors.extend(authority_contract_errors())
    errors.extend(visual_pedagogy_errors())
    return errors


def main() -> int:
    errors = validate_documents()
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(f"documentation validation failed with {len(errors)} error(s)", file=sys.stderr)
        return 1
    print("documentation navigation, authority, domain coverage, and visual-pedagogy contracts are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
