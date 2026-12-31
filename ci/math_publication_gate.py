#!/usr/bin/env python3
"""Route exact changed publication sources to the real built-site renderer.

MkDocs records source counts before Markdown conversion, including generated
compendium pages that their post-build hooks subsequently remove. This is
rendering assurance, not mathematical or editorial certification.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_math_typography import browser_math_audit, markdown_math_count

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "math-publication-manifest.json"
RENDERER_INPUTS = {
    "ci/math_publication_gate.py", "ci/audit_math_typography.py",
    "ci/renderer_browser_b01.py", "docs/javascripts/mkdocs-math.js",
    "mkdocs.yml", ".github/workflows/ci.yml", "requirements/browser-b01.txt",
}
SENTINEL = "PRIME_INFORMATION_GEOMETRY.md"
_pages: dict[str, dict] = {}


def selected_pages(paths: list[str], root: Path = ROOT) -> list[str]:
    """Select extant direct sources and generated editorial page identities."""
    selected = set()
    for name in paths:
        p = Path(name)
        if p.is_absolute() or ".." in p.parts:
            raise ValueError(f"unsafe publication source: {name}")
        if name in RENDERER_INPUTS:
            selected.add(SENTINEL)
        if not (root / p).is_file():
            continue  # deleted files are not new publications
        if name.startswith("docs/") and p.suffix == ".md":
            selected.add(p.relative_to("docs").as_posix())
        m = re.fullmatch(r"governance/erdos_compendium/editorial/(\d{4})\.md", name)
        if m:
            selected.add(f"erdos/problems/{m[1]}.md")
        m = re.fullmatch(r"governance/oai26_documentary/editorial/(\d{3})\.md", name)
        if m:
            selected.add(f"oai26/families/{m[1]}.md")
    return sorted(selected)


def on_pre_build(config, **kwargs):
    _pages.clear()


def on_page_markdown(markdown, page, config, files, **kwargs):
    source = page.file.src_uri
    if source in _pages:
        raise ValueError(f"duplicate publication source: {source}")
    _pages[source] = {
        "route": page.file.dest_uri,
        "renderer": ("documentary" if "documentary-mathjax.js" in markdown else "ordinary"),
        "expected": markdown_math_count(markdown),
    }
    return markdown


# Observe source after other Markdown-transforming hooks.
on_page_markdown.mkdocs_priority = -100


def on_post_build(config, **kwargs):
    site = Path(config["site_dir"])
    (site / MANIFEST).write_text(
        json.dumps({"schema": "GCL-MATH-PUBLICATION/1", "pages": _pages},
                   indent=2, sort_keys=True) + "\n", encoding="utf-8")


def plan(site: Path, selected: list[str]) -> tuple[dict[str, int], list[dict]]:
    from html.parser import HTMLParser

    class Wrappers(HTMLParser):
        count = 0
        def handle_starttag(self, tag, attrs):
            if "arithmatex" in dict(attrs).get("class", "").split():
                self.count += 1

    manifest = json.loads((site / MANIFEST).read_text(encoding="utf-8"))
    if manifest["schema"] != "GCL-MATH-PUBLICATION/1":
        raise ValueError("unsupported math publication manifest")
    counts, notes = {}, []
    for source in sorted(set(selected)):
        if source not in manifest["pages"]:
            raise ValueError(f"changed publication missing from build: {source}")
        row = manifest["pages"][source]
        route = Path(row["route"])
        if route.is_absolute() or ".." in route.parts or not (site / route).is_file():
            raise ValueError(f"missing or unsafe rendered route: {source}")
        if row["renderer"] == "documentary":
            notes.append({"source": source, "status": "separate-documentary-renderer"})
            continue
        if row["renderer"] != "ordinary" or type(row["expected"]) is not int or row["expected"] < 0:
            raise ValueError(f"invalid publication record: {source}")
        parser = Wrappers()
        parser.feed((site / route).read_text(encoding="utf-8"))
        if parser.count != row["expected"]:
            raise ValueError(f"source-to-wrapper mismatch: {source}: "
                             f"expected {row['expected']}, found {parser.count}")
        if row["expected"]:
            if route.as_posix() in counts:
                raise ValueError(f"duplicate publication route: {source}")
            counts[route.as_posix()] = row["expected"]
        else:
            notes.append({"source": source, "status": "no-standard-math"})
    return counts, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", type=Path, required=True)
    ap.add_argument("--selected-json", required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    selected = json.loads(args.selected_json)
    if not isinstance(selected, list) or not all(isinstance(x, str) for x in selected):
        raise ValueError("invalid selected publication list")
    counts, notes = plan(args.site, selected)
    results = browser_math_audit(args.site, list(counts), counts) if counts else []
    report = {"selected": selected, "notes": notes, "results": results}
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return int(not all(r["pass"] for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
