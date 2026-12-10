#!/usr/bin/env python3
"""Audit GitHub math syntax across Markdown and built MkDocs Arithmatex HTML.

A source-compatibility audit is not a substitute for a live GitHub KaTeX
render, and an HTML wrapper check is not a JavaScript/browser visual test.
"""
from __future__ import annotations

import argparse
import json
import re
import urllib.request
from collections import Counter
from pathlib import Path
from math_markdown_gate import issues as gate_issues

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "site", "node_modules", ".lake", "build", "dist"}
INLINE = re.compile(r"(?<!\\)(?<!\$)\$(?!\$)([^\n$]+?)(?<!\\)(?<!\$)\$(?!\$)")
DISPLAY = re.compile(r"(?<!\\)\$\$([\s\S]*?)(?<!\\)\$\$")
CODE = re.compile(r"(\x60+)(.*?)\1")
FENCE = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})")
ADJACENT = re.compile(r"[\w-]")
MATHLIKE = re.compile(r"\\[A-Za-z]+|[_^{}=<>+\-]")

def source_lines(text: str):
    """Yield line number, content outside code, and raw-HTML classification."""
    fence_char = None
    script = False
    for lineno, raw in enumerate(text.splitlines(), 1):
        match = FENCE.match(raw)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char = (marker[0], len(marker))
            elif marker[0] == fence_char[0] and len(marker) >= fence_char[1]:
                fence_char = None
            continue
        if fence_char is not None:
            continue
        if re.search(r"<(?:script|style)\b", raw, re.I):
            script = True
        if script:
            if re.search(r"</(?:script|style)>", raw, re.I):
                script = False
            continue
        yield lineno, CODE.sub("", raw), raw.lstrip().startswith("<")

def source_issues(path: Path, root: Path = ROOT):
    text = path.read_text(encoding="utf-8")
    label = path.relative_to(root).as_posix()
    issues = []
    kept = list(source_lines(text))
    public = label.startswith("docs/")
    for lineno, line, html in kept:
        if not line.strip():
            continue
        context = "html" if html else "markdown"
        for name, pattern in (
            ("legacy-inline-delimiter", r"\\\("),
            ("legacy-display-delimiter", r"\\\["),
        ):
            if re.search(pattern, line):
                issues.append({"path": label, "line": lineno, "kind": name,
                               "context": context, "sample": line.strip()[:160]})
        if re.search(r"\\operatorname\b", line):
            issues.append({"path": label, "line": lineno,
                           "kind": "github-unsupported-operatorname",
                           "context": context, "sample": line.strip()[:160]})
        for match in INLINE.finditer(line):
            left = line[match.start()-1] if match.start() else ""
            right = line[match.end()] if match.end() < len(line) else ""
            if ADJACENT.search(left) or ADJACENT.search(right):
                issues.append({"path": label, "line": lineno, "kind": "math-prose-adjacency",
                               "context": context, "sample": line.strip()[:160]})
        if public and not html:
            without_display = re.sub(r"(?<!\\)\$\$.*?(?<!\\)\$\$", "", line)
            single = re.sub(r"(?<!\\)\$\$", "", without_display)
            singles = list(re.finditer(r"(?<!\\)\$(?!\$)", single))
            if len(singles) % 2 and MATHLIKE.search(single):
                issues.append({"path": label, "line": lineno,
                               "kind": "unpaired-inline-dollar", "context": context,
                               "sample": line.strip()[:160]})
    ordinary = "\n".join(line for _, line, html in kept if not html)
    if len(re.findall(r"(?<!\\)\$\$", ordinary)) % 2:
        issues.append({"path": label, "line": 0, "kind": "unpaired-display-dollar",
                       "context": "markdown", "sample": "$$ display delimiters unbalanced"})
    return issues

def source_math_count(path: Path) -> int:
    return markdown_math_count(path.read_text(encoding="utf-8"))


def markdown_math_count(markdown: str) -> int:
    ordinary = "\n".join(line for _, line, html in source_lines(markdown) if not html)
    blocks = list(DISPLAY.finditer(ordinary))
    return len(blocks) + len(INLINE.findall(DISPLAY.sub("", ordinary)))

def rendered_issues(root: Path, site: Path):
    findings = []
    checked = 0
    for path in sorted((root / "docs").rglob("*.md")):
        if any(part in SKIP for part in path.relative_to(root).parts):
            continue
        # Documentary editions hand-author HTML and load their own pinned
        # MathJax. Their math never passes through Arithmatex; instead, check
        # their explicitly separate script path in the built HTML.
        documentary = path.read_text(encoding="utf-8")
        if "documentary-mathjax.js" in documentary:
            rel = path.relative_to(root / "docs").with_suffix("")
            html_path = site / rel / "index.html"
            if path.name == "index.md":
                html_path = site / rel.parent / "index.html"
            if not html_path.is_file():
                findings.append({"path": path.relative_to(root).as_posix(),
                                 "kind": "documentary-page-missing"})
                continue
            html = html_path.read_text(encoding="utf-8")
            checked += 1
            if ("documentary-mathjax.js" not in html
                    or "mathjax@3.2.2" not in html):
                findings.append({"path": path.relative_to(root).as_posix(),
                                 "kind": "documentary-mathjax-loader-missing"})
            continue
        expected = source_math_count(path)
        if not expected:
            continue
        rel = path.relative_to(root / "docs").with_suffix("")
        html_path = site / rel / "index.html"
        if path.name == "index.md":
            html_path = site / rel.parent / "index.html"
        if not html_path.is_file():
            findings.append({"path": path.relative_to(root).as_posix(),
                             "kind": "built-page-missing", "expected": expected})
            continue
        html = html_path.read_text(encoding="utf-8")
        actual = len(re.findall(r'class=["\x27]arithmatex["\x27]', html))
        checked += 1
        if actual < expected:
            findings.append({"path": path.relative_to(root).as_posix(),
                             "kind": "arithmatex-wrapper-shortfall",
                             "expected": expected, "actual": actual})
    return checked, findings

def github_render_probe(root: Path):
    """Render two public flagship pages through GitHub's real GFM HTML API.

    This observes the server renderer, not JavaScript MathJax in a browser.
    Network failures are reported explicitly, not counted as passes.
    """
    records = []
    for rel in ("docs/CMDG_CM4_MATHEMATICAL_NOTE.md",
                "docs/CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md",
                "docs/PRIME_INFORMATION_GEOMETRY.md",
                "docs/PRIME_INFORMATION_TRANSITION.md"):
        source = (root / rel).read_text(encoding="utf-8")
        payload = json.dumps({"text": source, "mode": "gfm",
                              "context": "grandchallenge/MATH-PROGRAMME"}).encode("utf-8")
        request = urllib.request.Request(
            "https://api.github.com/markdown", data=payload,
            headers={"Accept": "text/html", "Content-Type": "application/json",
                     "User-Agent": "GCL-typography-audit",
                     "X-GitHub-Api-Version": "2026-03-10"}, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=12) as response:
                html = response.read().decode("utf-8")
            has_math = bool(re.search(r"math-inline|math-display|class=.math\b|katex", html, re.I))
            records.append({"path": rel, "status": "ok" if has_math else "no-math-markers",
                            "html_bytes": len(html), "math_markup_observed": has_math})
        except (OSError, UnicodeError, ValueError) as exc:
            records.append({"path": rel, "status": "unavailable",
                            "reason": f"{type(exc).__name__}: {exc}"[:160]})
    return records


def browser_math_audit(site: Path, routes: list[str], expected_counts: dict[str, int] | None = None):
    """Paint actual built ordinary-Markdown pages with the site's own loader.

    Explicit routes only: callers choose the affected publication scope.
    Missing Chromium, CDN, or MathJax is a failed/unverified run, never PASS.
    Documentary HTML with its own loader needs its existing separate audit.
    """
    from renderer_browser_b01 import serve
    from playwright.sync_api import sync_playwright
    from urllib.parse import quote

    results = []
    with serve(site.resolve()) as base, sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        try:
            for route in routes:
                rel = Path(route)
                if rel.is_absolute() or ".." in rel.parts or not (site / rel).is_file():
                    raise ValueError(f"invalid built site route: {route}")
                for width in (1440, 390):
                    page = browser.new_page(viewport={"width": width, "height": 900})
                    errors = []
                    page.on("pageerror", lambda e: errors.append(str(e)[:250]))
                    record = {"route": route, "width": width}
                    try:
                        response = page.goto(base + quote(rel.as_posix()),
                                             wait_until="domcontentloaded", timeout=20000)
                        if response is None or response.status != 200:
                            raise RuntimeError("built page not served with HTTP 200")
                        expected = page.locator(".arithmatex").count()
                        if expected == 0:
                            raise RuntimeError("no Arithmatex wrappers: not an ordinary math page")
                        page.wait_for_function(
                            "() => !!window.MathJax?.startup?.promise", timeout=12000)
                        page.evaluate("() => Promise.race([MathJax.startup.promise, "
                                      "new Promise((_, reject) => setTimeout(() => reject("
                                      "new Error('MathJax startup timeout')), 15000))])")
                        metrics = page.evaluate("""() => {
                          const wrappers = [...document.querySelectorAll('.arithmatex')];
                          const errors = [...document.querySelectorAll('mjx-merror, .katex-error, [data-mjx-error]')];
                          const painted = wrappers.map(w => [...w.querySelectorAll('mjx-container')]);
                          const visible = e => {const r = e.getBoundingClientRect(), s = getComputedStyle(e);
                            return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';};
                          const bad = painted.flatMap((nodes,i) =>
                            nodes.length !== 1 || !visible(nodes[0]) ? [i+1] : []);
                          const clipped = painted.flatMap((nodes,i) => nodes.some(n => {
                            const r = n.getBoundingClientRect();
                            if (r.left >= -1 && r.right <= innerWidth+1) return false;
                            // A deliberately scrollable formula remains accessible.
                            for(let a=n.parentElement;a && a!==document.body;a=a.parentElement) {
                              const s=getComputedStyle(a), ar=a.getBoundingClientRect();
                              if (/auto|scroll/.test(s.overflowX) && ar.left>=-1 &&
                                  ar.right<=innerWidth+1 && a.scrollWidth>a.clientWidth) return false;
                            }
                            return true;
                          }) ? [i+1] : []);
                          return {wrappers:wrappers.length, painted:painted.flat().length,
                            failed_wrapper_indices:bad, clipped_wrapper_indices:clipped,
                            math_errors:errors.map(e=>e.getAttribute('data-mjx-error')||e.textContent||'error')};
                        }""")
                        record.update(metrics)
                        source_expected = (expected_counts or {}).get(route, expected)
                        record["source_expected"] = source_expected
                        record["javascript_errors"] = errors
                        record["pass"] = (metrics["wrappers"] == expected == source_expected
                            and metrics["painted"] == expected
                            and not metrics["failed_wrapper_indices"]
                            and not metrics["clipped_wrapper_indices"]
                            and not metrics["math_errors"] and not errors)
                    except Exception as exc:
                        record.update({"pass": False, "unverified": str(exc)[:400],
                                       "javascript_errors": errors})
                    finally:
                        page.close()
                    results.append(record)
        finally:
            browser.close()
    return results


def browser_self_test(root: Path):
    """Replay hostile and valid fixtures with the actual repository loader."""
    import html
    import shutil
    from tempfile import TemporaryDirectory

    fixtures = {
        "fraction.html": r"\frac{1}{2}",
        "aligned.html": r"\begin{aligned}a&=b\\c&=d\end{aligned}",
        "malformed.html": r"\frac{1}{",
        "undefined.html": r"\gclDefinitelyUndefined",
        "missing.html": r"x",
    }
    with TemporaryDirectory(prefix="gcl-math-render-") as tmp:
        site = Path(tmp)
        shutil.copyfile(root / "docs/javascripts/mkdocs-math.js", site / "loader.js")
        for route, expression in fixtures.items():
            (site / route).write_text(
                '<!doctype html><meta name="viewport" content="width=device-width">'
                '<span class="arithmatex">' + html.escape(r"\(" + expression + r"\)")
                + '</span><script src="loader.js"></script>', encoding="utf-8")
        counts = {route: 1 for route in fixtures}
        counts["missing.html"] = 2  # one intended formula never reached HTML
        records = browser_math_audit(site, list(fixtures), counts)
    positive = {"fraction.html", "aligned.html"}
    for record in records:
        record["fixture_pass"] = (
            "unverified" not in record
            and record["pass"] == (record["route"] in positive)
        )
    return records


def expected_browser_counts(root: Path, routes: list[str]) -> dict[str, int]:
    """Bind ordinary built routes to source counts, never self-count as proof."""
    counts = {}
    for route in routes:
        rel = Path(route)
        if rel.is_absolute() or ".." in rel.parts or rel.name != "index.html":
            raise ValueError(f"expected ordinary built index.html route: {route}")
        parent = rel.parent
        candidates = [root / "docs" / parent / "index.md"]
        if parent != Path("."):
            candidates.append(root / "docs" / parent.with_suffix(".md"))
        matches = [p for p in candidates if p.is_file()]
        if len(matches) != 1:
            raise ValueError(f"no unique ordinary Markdown source for {route}")
        if "documentary-mathjax.js" in matches[0].read_text(encoding="utf-8"):
            raise ValueError(f"documentary route requires separate renderer audit: {route}")
        counts[route] = source_math_count(matches[0])
        if not counts[route]:
            raise ValueError(f"no standard math in source for {route}")
    return counts

def audit(root: Path = ROOT, site: Path | None = None, github_live: bool = False):
    paths = sorted(p for p in root.rglob("*.md")
                   if not any(part in SKIP for part in p.relative_to(root).parts))
    issues = []
    for path in paths:
        issues.extend(source_issues(path, root))
    report = {
        "schema": "GCL-MATH-TYPOGRAPHY-AUDIT/1",
        "scanned_markdown_files": len(paths),
        "scanned_public_markdown_files": sum(p.is_relative_to(root / "docs") for p in paths),
        "findings": issues,
    }
    # Report newly detectable body defects separately from the historical
    # diagnostic taxonomy. No retroactive hard gate on unchanged manuscripts.
    report["tex_body_findings"] = [
        {"path": p.relative_to(root).as_posix(), "line": line,
         "kind": kind, "sample": context[:160]}
        for p in paths
        for kind, context, line in gate_issues(p.read_text(encoding="utf-8"))
        if kind.startswith("tex-")
    ]
    report["tex_body_findings_by_kind"] = dict(Counter(
        f["kind"] for f in report["tex_body_findings"]))
    report["findings_by_kind_and_context"] = dict(Counter(
        f["kind"] + ":" + f["context"] for f in issues
    ))
    report["top_markdown_paths"] = Counter(
        f["path"] for f in issues if f["context"] == "markdown"
    ).most_common(20)
    if github_live:
        report["github_render_probe"] = github_render_probe(root)
    if site is not None:
        checked, rendered = rendered_issues(root, site)
        report["rendered_math_pages_checked"] = checked
        report["rendered_findings"] = rendered
    return report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--site-dir", type=Path)
    ap.add_argument("--output", type=Path)
    ap.add_argument("--github-live", action="store_true",
                    help="Probe GitHub GFM for the selected mathematical pages")
    ap.add_argument("--browser-self-test", action="store_true",
                    help="Replay real renderer positive and hostile fixtures")
    ap.add_argument("--browser-route", action="append", default=[],
                    help="Audit an exact built HTML route at desktop and mobile widths")
    ap.add_argument("--gate", action="store_true",
                    help="Fail on mathematical typography defects in flagged public mathematical pages")
    args = ap.parse_args()
    root = args.root.resolve()
    if args.browser_self_test:
        records = browser_self_test(root)
        print(json.dumps(records, indent=2))
        return int(not all(r["fixture_pass"] for r in records))
    report = audit(root, args.site_dir, github_live=args.github_live)
    if args.browser_route:
        if args.site_dir is None:
            ap.error("--browser-route requires --site-dir")
        report["browser_math_audit"] = browser_math_audit(
            args.site_dir, args.browser_route,
            expected_browser_counts(root, args.browser_route))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                               encoding="utf-8")
    summary = {}
    for finding in report["findings"] + report.get("rendered_findings", []):
        summary[finding["kind"]] = summary.get(finding["kind"], 0) + 1
    print(f"mathematical typography: {report['scanned_markdown_files']} repository Markdown "
          f"files; {report['scanned_public_markdown_files']} public pages; "
          f"findings={json.dumps(summary, sort_keys=True)}")
    if "rendered_math_pages_checked" in report:
        print(f"MkDocs rendered math pages checked: {report['rendered_math_pages_checked']}")
    print(f"TeX body diagnostics: {len(report['tex_body_findings'])}")
    if args.browser_route and not all(r["pass"] for r in report["browser_math_audit"]):
        return 1
    if args.gate:
        targets = {"docs/CMDG_CM4_MATHEMATICAL_NOTE.md",
                   "docs/CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md",
                   "docs/PRIME_INFORMATION_GEOMETRY.md",
                   "docs/PRIME_INFORMATION_TRANSITION.md"}
        errors = [f for f in report["findings"] + report.get("rendered_findings", [])
                  if f["path"] in targets and f.get("context", "markdown") == "markdown"]
        if errors:
            for issue in errors:
                print(f"ERROR {issue['path']}:{issue.get('line', 0)} {issue['kind']}")
            return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
