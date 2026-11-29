---
type: guide
folder: Resources
absorbs: [kna-0002]
---

# Resources Guide

## Purpose

`Resources/` is your practitioner reference library. Methodologies, frameworks, ways of working, books, templates, business reference material. The stuff you read for ideas and patterns.

Three folders share adjacent territory; the distinction matters:

- **Resources** (here): methodology and reference. The theory and templates you draw on. Ask: do I read this to decide how to do something?
- **Knowledge** (`Knowledge/`): your operating policy. Rules, tagging policy, domain notes that agents read at runtime. Ask: should behaviour change every time this page changes?
- **Intelligence** (`Intelligence/`): external scanning. The market, the defence landscape, competitors, literature. Ask: is this about them, not us?

If it's a method or framework you apply to your work, it's in Resources. If it's a rule about how the vault or agents work, it's in Knowledge. If it's information about the outside world, it's in Intelligence.

The three are kept apart because they go wrong in different ways. A rule in `Knowledge/` is followed every time, by you and by your AI, so a stale rule misleads every piece of work until someone fixes it; that is why rules are few and numbered. A page here informs rather than governs, so this folder can grow without that risk. Pages in `Intelligence/` go out of date without anyone touching them, because the outside world changes; that is why they carry `last_reviewed:` (see the [[Intelligence/Intelligence Guide|Intelligence Guide]]).

Two cases fit two folders at once, and each splits:

- **A method you have made compulsory.** "Always run `eligibility-check` before drafting a bid" is a rule: one numbered line in `Knowledge/rules.md`. The method it calls on stays where it lives (here, or in `Skills/`), and the rule links to it.
- **An outside requirement you must meet.** A regulation, a MOD policy or a customer's standard is described where the pack keeps public reference (MOD policy and standards are listed in [[Resources/Reference/MOD Policy Library|MOD Policy Library]]). The duty it puts on your business is a numbered rule in `Knowledge/rules.md` that links to it. The two change at different times: the publisher revises the requirement, you revise how you meet it.

## Structure

```
Resources/
├── Resources Guide.md              (this file)
├── Methods/
│   ├── Methods Guide.md
│   ├── Kanban/
│   ├── Scrum/
│   └── ...
├── Ways of Working/
│   ├── Ways of Working Guide.md
│   ├── Meeting Agreements.md
│   ├── Task Writing Guidelines.md
│   └── ...
├── Books/
│   ├── Books Guide.md
│   ├── Library.md                  (create with your first book note)
│   └── <Book Note>.md
├── Business/
│   ├── Business Guide.md
│   └── <Business reference>.md
├── Frameworks/
│   ├── Frameworks Guide.md
│   ├── Cynefin/
│   └── ...
├── Reference/
│   ├── Reference Guide.md
│   └── <General reference material>.md
└── Templates/
    ├── Templates Guide.md
    └── <Template name>.md
```

**Methods.** Methodology theory: Kanban, Scrum, Lean, Agile, Cost of Delay, methodology-adjacent frameworks. Theory, not practice.

**Ways of Working.** Your own internal practices that govern how you work. Meeting agreements, task-writing conventions, working norms. The practice layer on top of methodology.

**Books.** Book notes, reading lists, library inventory. `Library.md`, which you create with your first book note, is the canonical reading list index.

**Business.** Business reference material: pricing strategy, sales playbooks, generic business doctrine that informs how you run the company.

**Frameworks.** Sense-making and decision-making frameworks: Cynefin, Wardley Mapping, OKRs, others. Tools you reach for to think through specific kinds of problems.

**Reference.** General reference material that doesn't fit the other buckets. Use sparingly. If something belongs in Reference for more than six months without finding a more specific home, the subfolder structure may need a new entry.

**Templates.** Reusable document templates: meeting agendas, decision records, retrospective formats. Templates you fill in, not policies you follow. Note templates (for a contact, an engagement, a daily note) live in the root `Templates/` folder instead; see the [[Templates/Templates Guide|Templates Guide]].

## Writing a resource note

**The in-scope test.** Resources is a practitioner reference library. If you'd read this material to learn something, it belongs here. If it tells agents how to behave, it belongs in `Knowledge/`. If it's market data, it belongs in `Intelligence/`.

**Avoid the eclectic-mix anti-pattern.** Resources can drift into a junk drawer if you let any unstructured material land here. Use the seven subfolders. If something doesn't fit any of them, it probably doesn't belong in Resources.

**Don't put service offerings here.** Training and coaching offerings, even if methodology-flavoured, are customer-facing services. They belong in `Capabilities and Services/Customer-Facing Services/`.

**Book notes.** One file per book. Title, author, source link, your notes. If the book sparked an operating idea worth testing, note it in your hypotheses page (if you keep one; see the [[Knowledge/Knowledge Guide|Knowledge Guide]]).

## Lifecycle

Resource notes are `status: active` and stay that way; they change by being edited. Book notes are the exception, with their own reading statuses (see the [[Resources/Books/Books Guide|Books Guide]]).

## Frontmatter

```yaml
---
type: method | framework | book-note | template | reference
status: active
created: YYYY-MM-DD
source: <citation or URL>
tags: [...]
---
```

## Canonical example

The shipped Foothold defaults include the seven-subfolder structure. Add your own methodology notes, framework writeups, and book notes as you go. The structure tells you where each piece belongs.

## Related

- [[Knowledge/Knowledge Guide|Knowledge Guide]]: operating policy, distinct from reference
- [[Intelligence/Intelligence Guide|Intelligence Guide]]: external scanning, distinct from reference
- [[Templates/Templates Guide|Templates Guide]]: note templates
