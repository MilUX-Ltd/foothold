#!/usr/bin/env python3
"""build_pages.py: build the text of the reference pages from the vault template.

    python3 tools/build_pages.py            # print a summary, write nothing
    python3 tools/build_pages.py --write    # write data/foothold-pages.json

The Foothold site shows these pages, and its connector returns them (foothold-site ADR 0010).
The file holds the text of the defence-layer pages on the map: public bodies, networks,
clusters, programmes, frameworks, portals, event series and the pack's worked example. It never
holds a skill, a contact page, a company page other than the worked example, or a template.

A page is served only if its text passes every rule below. A page that fails is listed under
`withheld` with the reasons, and its text is left out, so a fault keeps the page in the download
rather than stopping the release. The people the reference pages name are public figures from
cited public sources, and are served; their personal contact details are not:

- no email address except the reviewed mailboxes in tools/served-mailboxes.txt;
- no mobile phone number (an organisation's switchboard may stay);
- no link to a contact page, except to a name in tools/served-names.txt, which becomes text;
- no phrase from tools/served-denylist.txt, which reads as an instruction to an AI;
- no fill-in marker.

Links to served pages become `[text](page:<slug>)`; links to anything else become their text.

Standard library only. The output is the same on every run for the same input.
"""

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_map  # noqa: E402
import schema_check as sc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = "data/foothold-pages.json"
SCHEMA_VERSION = "1.0.0"
CONTACTS = "CRM/contacts/"

LINK = re.compile(r"(!?)\[\[([^\]]+)\]\]")
COMMENT = re.compile(r"<!--.*?-->", re.S)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?:\+44\s?(?:\(0\)\s?)?7|\b07)\d{3}[\s-]?\d{3}[\s-]?\d{3}\b")


@dataclass
class Rules:
    mailboxes: set = field(default_factory=set)
    names: set = field(default_factory=set)
    denylist: list = field(default_factory=list)


def _lines(path):
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            out.append(line)
    return out


def load_rules(root=ROOT):
    tools = Path(root) / "tools"
    return Rules(
        mailboxes={m.lower() for m in _lines(tools / "served-mailboxes.txt")},
        names=set(_lines(tools / "served-names.txt")),
        denylist=[p.lower() for p in _lines(tools / "served-denylist.txt")],
    )


def refusals(text, rules):
    """The reasons a page's text may not be served. An empty list means it may."""
    reasons = []
    for name in rules.names:
        text = text.replace(name, "")
    if any(m.lower() not in rules.mailboxes for m in EMAIL.findall(text)):
        reasons.append("email")
    if PHONE.search(text):
        reasons.append("phone")
    lowered = text.lower()
    if any(phrase in lowered for phrase in rules.denylist):
        reasons.append("instruction")
    if "{{" in text:
        reasons.append("placeholder")
    return reasons


def serve_text(text, resolve, rules):
    """Return (body, links, reasons) for one page's text, frontmatter already removed.

    `resolve(target)` says what a wikilink names: ("served", slug), ("contact", None) or
    ("other", None).
    """
    links, reasons = [], []

    def replace(match):
        embed, inner = match.group(1), match.group(2)
        target = sc.link_target(inner)
        parts = inner.split("|", 1)
        shown = parts[1].strip() if len(parts) > 1 else target.rsplit("/", 1)[-1]
        if embed:
            return shown
        kind, slug_ = resolve(target)
        if kind == "served":
            links.append(slug_)
            return f"[{shown}](page:{slug_})"
        if kind == "contact" and shown not in rules.names and target.rsplit("/", 1)[-1] not in rules.names:
            if "contact" not in reasons:
                reasons.append("contact")
        return shown

    body = COMMENT.sub("", text)
    body = LINK.sub(replace, body).strip("\n")
    reasons += [r for r in refusals(body, rules) if r not in reasons]
    return body, sorted(set(links)), reasons


def slug(ident):
    return re.sub(r"[^a-z0-9]+", "-", ident.lower()).strip("-")


def unique_slugs(idents):
    out, used = {}, {}
    for ident in sorted(idents):
        base = slug(ident)
        used[base] = used.get(base, 0) + 1
        out[ident] = base if used[base] == 1 else f"{base}-{used[base]}"
    return out


def build(root=ROOT):
    root = Path(root)
    rules = load_rules(root)
    map_data = build_map.build(root)
    vault = sc.Vault(root)
    resolver = build_map.Resolver(vault)
    template = root / sc.TEMPLATE
    nodes = {n["path"]: n for n in map_data["nodes"] if n["layer"] == "defence"}

    texts, withheld = {}, {}
    for rel, node in nodes.items():
        if rel.startswith("Templates/"):
            withheld[node["id"]] = ["template"]
            continue
        raw = (template / rel).read_text(encoding="utf-8")
        match = sc.FRONTMATTER.match(raw)
        texts[rel] = raw[match.end():] if match else raw

    def resolver_for(served):
        def resolve(target):
            rel = resolver.page(target)
            if rel is None:
                return ("other", None)
            if rel.startswith(CONTACTS):
                return ("contact", None)
            if rel in served:
                return ("served", served[rel])
            return ("other", None)
        return resolve

    # Whether a page may be served depends only on its own text, so one pass decides the set
    # and a second writes each page's links against it.
    provisional = {rel: "x" for rel in texts}
    servable = []
    for rel, text in sorted(texts.items()):
        _, _, reasons = serve_text(text, resolver_for(provisional), rules)
        if reasons:
            withheld[nodes[rel]["id"]] = reasons
        else:
            servable.append(rel)
    slugs = unique_slugs([nodes[rel]["id"] for rel in servable])
    served = {rel: slugs[nodes[rel]["id"]] for rel in servable}

    pages = []
    for rel in servable:
        node = nodes[rel]
        body, links, _ = serve_text(texts[rel], resolver_for(served), rules)
        page = {
            "id": node["id"],
            "slug": served[rel],
            "path": rel,
            "title": node["name"],
            "kind": node["kind"],
            "body": body,
            "links": links,
        }
        reviewed = build_map.first(vault.pages.get(rel, ({}, ""))[0], "last_reviewed")
        if reviewed:
            page["last_reviewed"] = reviewed
        pages.append(page)

    return {
        "schema_version": SCHEMA_VERSION,
        "pack_version": map_data["pack_version"],
        "pages": sorted(pages, key=lambda p: p["id"]),
        "withheld": [{"id": i, "reasons": withheld[i]} for i in sorted(withheld)],
    }


def render(data):
    return json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def problems(data, rules):
    """Faults in a built pages file. An empty list means it is fit to publish."""
    out = []
    slugs = {p["slug"] for p in data["pages"]}
    for page in data["pages"]:
        if page["path"].startswith(("Skills/", CONTACTS, "Templates/")):
            out.append(f"pages: {page['id']} is not a reference page")
        for reason in refusals(page["body"], rules):
            out.append(f"pages: {page['id']} fails the {reason} rule")
        for link in page["links"]:
            if link not in slugs:
                out.append(f"pages: {page['id']} links to a page that is not served: {link}")
    return out


def main():
    data = build()
    faults = problems(data, load_rules())
    reasons = {}
    for item in data["withheld"]:
        for reason in item["reasons"]:
            reasons[reason] = reasons.get(reason, 0) + 1
    print(f"pages served {len(data['pages'])}, withheld {len(data['withheld'])}: {dict(sorted(reasons.items()))}")
    if "--withheld" in sys.argv:
        for item in data["withheld"]:
            print(f"  {item['id']}: {', '.join(item['reasons'])}")
    for fault in faults:
        print("  -", fault)
    if "--write" in sys.argv and not faults:
        target = ROOT / OUTPUT
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(data), encoding="utf-8")
        print(f"wrote {OUTPUT}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
