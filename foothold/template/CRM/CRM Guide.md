---
type: guide
folder: CRM
---

# CRM Guide

## Purpose

`CRM/` is the people and organisations you have or might have a working relationship with. Distinct from `Intelligence/defence-landscape/`, which is the public map of who-is-who in the sector. Defence-landscape pages point at CRM entries; CRM is where each entity actually lives.

The discipline of CRM is what makes the rest of the vault valuable. Contact pages carry the relationship knowledge that lets {{pack_owner_first}} (and {{pack_owner_first}}'s agents) move fast: who knows who, what conversations have happened, what's outstanding, what's been agreed. Without that, your vault is a filing cabinet. With it, it's a working second-brain.

## Structure

```
CRM/
├── CRM Guide.md                (this file)
├── contacts/
│   ├── active contacts/
│   ├── reference contacts/
│   └── archive/
├── organisations/
│   ├── defence companies/
│   ├── mod/
│   ├── non-defence companies/
│   └── academic and research/
└── networks/
    ├── <Formal Defence Network>/
    ├── <SME Peer Network>/
    └── <Identity Network>/
```

### contacts/

People you interact with. Three subfolders:

- **`active contacts/`** — people you have current or recent contact with. The page captures what you know about them: role, organisation, how you met, what they care about, conversations to date, things outstanding.
- **`reference contacts/`** — people you may not know personally but who matter to your domain: industry figures, named subject-matter experts, public officials whose moves affect your space. No relationship intelligence; these are pointer pages.
- **`archive/`** — people you no longer interact with. Pages preserved for search, with `status: archived`.

### organisations/

Organisations split by sector. The default subfolders match the defence-sector founder lens:

- **`defence companies/`** — commercial defence suppliers, primes, SMEs.
- **`mod/`** — Ministry of Defence entities, National Armaments structure, executive agencies. Uses the parent-folder pattern for rebrands and reorganisations (see below).
- **`non-defence companies/`** — partners, customers, suppliers outside defence.
- **`academic and research/`** — universities, research labs, think tanks.

Adapt these subfolders to your sector. The default reflects the defence orientation of the pack; another sector might split into `customers/`, `suppliers/`, `partners/`.

### networks/

Networks of people you belong to or engage with. Three flavours, each documented in a separate subfolder:

- **Formal networks** — defined memberships with a coordinator and a clear list (regional defence and security clusters, named industry working groups, formal advisory boards).
- **SME peer networks** — informal but recurring groupings of founders and operators (peer learning groups, founder dinners, mastermind cohorts).
- **Identity networks** — groupings based on shared identity rather than formal structure (Reservists, Veterans, alumni networks, professional certifications). These are powerful for trust-based introductions but light on formal coordination.

Each network has its own subfolder with an index page listing the network's purpose, members or member-clubs where public, the coordinator if there is one, and any standing engagements.

## Writing a CRM page

### Contacts

The `add-contact` skill is the primary way to add a contact. It pulls public information, drafts the page, and asks you to confirm before writing. Long-tail additions follow the same shape manually: insert the [[Templates/Contact|Contact template]].

**Active vs reference.** If you have a working relationship or a recent conversation, the contact is active. If you just need a pointer page for someone you don't directly engage with, it's reference. Don't fudge the line: active pages carry relationship intelligence that reference pages should not.

**Archiving.** Move a page from `active contacts/` to `archive/` when the relationship has ended. Don't delete: search continuity matters and old context is often useful later.

### Organisations

The `add-organisation` skill handles standard adds; by hand, insert the [[Templates/Organisation|Organisation template]]. Three patterns earn special attention:

**MOD-body rebrands.** When a public body is renamed or restructured, the right pattern is one page per current identity, not parallel pages for old and new. Each renamed page carries:

- A `former_name:` frontmatter entry preserving the old name for search.
- A rename callout under the title citing the source announcement.
- The original page content preserved under a "Historical content (pre-rename)" section if it carries useful context, otherwise migrated into the body and the old page deleted.

**Parent-child structures.** When a parent organisation has named children (a holding company with operating subsidiaries, a department with executive agencies), use a parent-named folder containing both the parent page and each child:

```
mod/
└── National Armaments Delivery/
    ├── National Armaments Delivery.md   (parent)
    ├── National Armaments International (NA-Intl).md   (child)
    ├── National Armaments Materiel (NA-M).md            (child)
    └── ...
```

Children carry `parent:` in frontmatter pointing at the parent page. This absorbs reorganisations cleanly: when the parent restructures, you adjust the parent page and the child pages without breaking inbound wikilinks to children.

**Engagement history.** Active organisation pages capture engagement history: meetings, decisions, what they're working on, what's outstanding. This is the relationship knowledge that makes CRM worth maintaining. Lose it and the folder becomes a directory.

### Networks

Add networks deliberately. A network page exists when there's a coordinator, a list of members, a platform where the network communicates, and a reason to track engagement across all of those at once. A loose Slack channel of acquaintances is not yet a network; promote it to one when patterns become persistent.

## Lifecycle

Each kind of CRM page has a small set of lower-case `status:` values:

- **Contacts:** `active`, `reference`, `archived`. The status follows the subfolder. See the [[CRM/contacts/Contacts Guide|Contacts Guide]].
- **Organisations:** `active`, `target`, `alumni`, `dormant`. See the [[CRM/organisations/Organisations Guide|Organisations Guide]].
- **Networks:** `active`, `dormant`. See the [[CRM/networks/Networks Guide|Networks Guide]].

Move a page, or change its status, when the relationship changes. Don't delete; the history is the value.

## Frontmatter

### contacts

```yaml
---
type: contact
name: <full name>
status: active | reference | archived
created: YYYY-MM-DD
updated: YYYY-MM-DD
last-contact: YYYY-MM-DD
organisation: "[[CRM/organisations/<category>/<org>|<org>]]"
role: "<their current role>"
linkedin: https://...
email: ...
phone: ...
lawful_basis: legitimate-interests | consent | contract | legal-obligation
tags: [...]   # include the matching lb-* tag, e.g. lb-legitimate-interests
---
```

`lawful_basis:` records the UK GDPR Article 6 basis on which you process the contact's personal data. Every contact has exactly one; mirror it with an `lb-*` tag. See `Knowledge/tagging-policy.md` for the four bases and when each applies.

### organisations

```yaml
---
type: organisation
name: <canonical name>
status: active | target | alumni | dormant
created: YYYY-MM-DD
updated: YYYY-MM-DD
website: https://...
sector: defence | non-defence | mod | academic
parent: "[[CRM/organisations/.../<parent>|<parent>]]"   # for child orgs
former_name: "<old name>"                                # for rebrands
tags: [...]
---
```

### networks

```yaml
---
type: network
flavour: formal | peer | identity
status: active | dormant
created: YYYY-MM-DD
coordinator: "[[CRM/contacts/active contacts/<name>|<name>]]"
platform: "<where the network meets>"
---
```

## Canonical example

Start from the [[Templates/Contact|Contact template]] for a contact and the [[Templates/Organisation|Organisation template]] for an organisation. The templates match the frontmatter above.

For a finished organisation page, see `CRM/organisations/<your sector>/<canonical example>.md`: frontmatter, executive summary, products or services, key contacts table (using escaped pipes in wikilinks per `Knowledge/rules.md`), recent engagement, outstanding items, public links.

For a finished contact, see [[CRM/contacts/active contacts/Matt Odell|Matt Odell]]: one-paragraph biography, role and organisation, how you met, conversation history, outstanding items, public links.

## Related

- [[CRM/contacts/Contacts Guide|Contacts Guide]]: contacts
- [[CRM/organisations/Organisations Guide|Organisations Guide]]: organisations
- [[CRM/networks/Networks Guide|Networks Guide]]: networks
- [[Templates/Templates Guide|Templates Guide]]: the note templates
