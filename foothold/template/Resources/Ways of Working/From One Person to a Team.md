---
type: guide
status: active
created: 2026-11-28
last_reviewed: 2026-11-28
tags: [ways-of-working, team]
absorbs: [kna-0006]
---

# From One Person to a Team

Foothold is built for one person first. A vault run by one person relies on things nobody wrote down: which page is the real one, what counts as finished, where the sensitive material is kept, why a page says what it says. That works while the owner is the only reader. The second person, or a second AI tool, arrives and finds none of it. This page sets out four checks to run before that happens, then the practical set-up.

## The short version

Run the vault alone until it earns its place in your week. Name one curator before the second person starts. Decide where material some people must not see is kept. Make sure live work can be picked up from the vault alone. Choose how the vault syncs before two people edit it.

## Four checks before the second person starts

### 1. It already works for one person

Is the vault used every day, and corrected when it gets something wrong? If one person will not keep it up, two will not either, and a second person multiplies a system nobody trusts. Start with whoever owns business development, because the defence-landscape pages, `eligibility-check` and `bid-response` serve that seat first. Add the second person once the first would miss the vault if it were gone.

### 2. One named curator

One person decides what becomes part of the vault for good, and has the time in their diary to do it. In a small firm that is usually the operations lead rather than the managing director, because the weekly review is a standing job. Everyone else's new notes land in `Inbox/`, and the curator files or promotes them (rule R-06: promotion is deliberate). Without a curator, every person's version counts the same, and the same organisation ends up described on several pages (rule R-04: one home per entity). The `curator` skill does the mechanical part, fixing broken links and missing frontmatter and listing the rest for a person to decide. The write boundaries in `CLAUDE.md` say who may write where.

### 3. What each person and tool can open

For each person, and each AI tool acting for them, can you say what they can open by where it is kept, rather than by what they have been asked not to read? Everyone reading everything is a sound default for a small team. The check is for material some people or tools must not see: client-confidential work, contract terms, personnel records, the detail of how your systems are secured.

- Some material never goes in the vault at all. [[Resources/Ways of Working/Where Your Data Lives|Where Your Data Lives]] lists it.
- For the rest, keep it outside the shared vault and link to it, in a store that a given account either opens or cannot. `CLAUDE.md` already says to keep sensitive files out of the vault and link them.
- The `#confidential` tag marks a page that must not be shared outside your organisation, and your AI checks for it before any outbound use ([[Knowledge/tagging-policy|Tagging Policy]]). It is an instruction, not a lock. A store an account cannot open still holds on the day an instruction is missed, which is the same reason `CLAUDE.md` asks for write boundaries to be enforced at the tool layer rather than by instruction alone.
- Keep AI tools on a tighter rein than people.

### 4. Live work can be picked up from the vault

Could the second person, or a new AI session that remembers nothing of the work, pick up a live task from what is written in the vault, without asking the person who started it? If the state of the work lives in one head, the vault is still one person's.

- Keep each initiative's or engagement's status, tasks and decisions on its page, as `CLAUDE.md` describes for a vault without a separate tracking system.
- Hand work over with the brief template in `CLAUDE.md`: context, constraints, source material, the specific ask, what is out of scope.
- Record what worked as well as what went wrong. The weekly retrospective in [[How to Use This Vault]] asks both, and a record made only of failures teaches a newcomer the wrong lessons.
- Put progress in the vault, not only in a conversation with your AI, which ends with the session.

## Sync, updates and costs

- **Sync.** Choose how the vault syncs before two people edit it, never after. Obsidian Sync is the paid option with no set-up; a private Git repository is free and keeps a history of every change. [[Resources/Ways of Working/Sync and Backup|Sync and Backup]] compares the options. Never point two sync systems at the same folder.
- **Updates.** `/foothold-update` brings a new Foothold release into one vault and asks before it changes anything. Agree that only the curator runs it, and avoid two people editing the same file at the same time.
- **Who needs an AI subscription.** Only the people who work in the vault through an AI tool. Colleagues who only read it can use the free Vault Viewer, a single HTML file in the [Foothold repository](https://github.com/MilUX-Ltd/foothold) (`tools/vault-viewer/`) that opens a vault in Chrome, Edge or Brave with no install and no network requests.
- **What to bring in.** Leave documents in the systems that already hold them; do not migrate a whole document store. The vault is the working layer: strategy, customer relationships, live engagements and the defence-landscape pages. `/import-relationships` brings your current contacts across; everything else earns its place one page at a time.

## Related

- [[Resources/Ways of Working/Sync and Backup|Sync and Backup]]
- [[Resources/Ways of Working/Where Your Data Lives|Where Your Data Lives]]
- [[Knowledge/rules|Rules]]
- [[Inbox/Inbox Guide|Inbox Guide]]
