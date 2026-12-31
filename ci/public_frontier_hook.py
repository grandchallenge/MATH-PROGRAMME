"""Single editorial projection; detect changed protected source bytes, never promote claims."""
from __future__ import annotations
from datetime import date
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs/assets/public_research_frontier.json"
MARKER = "<!-- GCL_PUBLIC_FRONTIER -->"
DATE = "<!-- GCL_PUBLIC_FRONTIER_DATE -->"
PAGES = {"index.md", "CURRENT_WORK.md"}
FEATURED_IDS = ("SCC", "CM", "CSM")
BASE = "https://grandchallenge.ai/MATH-PROGRAMME/"

def digest(root, patterns):
    """Hash sorted source identities; adding a matching successor also changes it."""
    paths = sorted({p for pattern in patterns for p in root.glob(pattern) if p.is_file()})
    if not paths:
        raise ValueError("frontier source selection is empty")
    return sha256("".join(f"{p.relative_to(root).as_posix()}:{sha256(p.read_bytes()).hexdigest()}\n"
                          for p in paths).encode()).hexdigest()

def load(record=RECORD, root=ROOT):
    data = json.loads(record.read_text())
    if data.get("record_type") != "GCL_PUBLIC_RESEARCH_FRONTIER/1":
        raise ValueError("wrong frontier schema")
    date.fromisoformat(data["reviewed"])
    if not re.fullmatch("[a-f0-9]{40}", data["source_head"]):
        raise ValueError("missing source head")
    ids = set()
    stale = []
    for row in data["campaigns"]:
        for field in ("id", "category", "title", "status", "finding", "boundary", "page", "evidence"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError("missing frontier field: " + field)
        date.fromisoformat(row["reviewed"])
        if row["reviewed"] > data["reviewed"]:
            raise ValueError("campaign review later than edition")
        if row["id"] in ids or not row["evidence"].startswith("https://github.com/grandchallenge/"):
            raise ValueError("duplicate campaign or unbound evidence")
        ids.add(row["id"])
        if not re.fullmatch(r"[a-zA-Z0-9_/.-]+/", row["page"]) or ".." in row["page"].split("/"):
            raise ValueError("invalid page")
        if not row["sources"] or any(p.startswith("/") or ".." in p.split("/") for p in row["sources"]):
            raise ValueError("unsafe source pattern")
        if not re.fullmatch("[a-f0-9]{64}", row["sha256"]):
            raise ValueError("missing source identity")
        if digest(root, row["sources"]) != row["sha256"]:
            stale.append(row["id"])
    if not ids:
        raise ValueError("empty frontier")
    return data, stale

def render(data, stale, cards=True):
    parts = [f'<p class="home-kicker">Editorial review · {escape(data["reviewed"])} · selected research, not certification</p>']
    if cards:
        parts.append('<div class="home-research-grid">')
    for r in data["campaigns"]:
        label = ' Source has changed; consult linked records for newer work.' if r["id"] in stale else ''
        e = {k: escape(v, quote=True) for k,v in r.items() if isinstance(v,str)}
        parts.extend(['<article class="home-research-card">' if cards else '<article>',
                      f'<p class="home-kicker">{e["category"]} · reviewed {e["reviewed"]}</p>',
                      f'<h3>{e["title"]}</h3>',
                      f'<p class="home-research-status">{e["status"]}</p>',
                      f'<p>{e["finding"]}</p>',
                      f'<p class="home-research-boundary"><strong>Boundary:</strong> {e["boundary"]}{label}</p>',
                      f'<p class="home-card-links"><a href="{BASE}{e["page"]}">Explore research</a> · <a href="{e["evidence"]}">Evidence record</a></p>',
                      '</article>'])
    if cards:
        parts.append('</div>')
    return '\n'.join(parts)

def on_config(config, **kwargs):
    data, _ = load()
    config["copyright"] = "Grand Challenge Labs · Mathematics Programme · Editorial edition " + data["reviewed"][:7].replace("-", ".")
    return config

def on_pre_build(config, **kwargs):
    _, stale = load()
    print("PUBLIC_FRONTIER_FRESHNESS " + json.dumps({"stale": stale}))

def on_page_markdown(markdown, page, config, files, **kwargs):
    if page.file.src_uri not in PAGES:
        return markdown
    if markdown.count(MARKER) != 1:
        raise ValueError("frontier marker missing or repeated")
    data, stale = load()
    if page.file.src_uri == "index.md":
        if markdown.count(DATE) != 1:
            raise ValueError("frontier date marker missing or repeated")
        markdown = markdown.replace(DATE, "GCL research reviewed · " + data["reviewed"])
        # Only three editorially selected GCL developments on the homepage.
        rows = {row["id"]: row for row in data["campaigns"]}
        data = {**data, "campaigns": [rows[cid] for cid in FEATURED_IDS]}
    return markdown.replace(MARKER, render(data, stale))
