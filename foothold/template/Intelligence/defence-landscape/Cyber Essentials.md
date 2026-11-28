---
type: guide
category: defence-landscape
status: active
created: 2026-11-28
last_reviewed: 2026-11-28
parent: "[[Intelligence/defence-landscape/Defence Landscape Index|Defence Landscape Index]]"
source: NCSC Cyber Essentials requirements v3.3 and IASME
source-url: https://www.ncsc.gov.uk/files/cyber-essentials-requirements-for-it-infrastructure-v3-3.pdf
tags: [defence-landscape, uk-defence, cyber-essentials, compliance]
absorbs: [cas-0002]
---

# Cyber Essentials

This page is a guide to published rules as at 28 November 2026. It is not legal advice. Where it and the NCSC requirements disagree, the NCSC requirements win. The scheme is revised each April, so check the requirements version and the question set every spring.

Cyber Essentials is the government-backed certification of five basic technical controls. In defence it is also the first thing MOD's Defence Cyber Certification asks for: MOD has asked every industry partner to reach Level 0 of that scheme by 31 December 2026, including Cyber Essentials across the business-critical systems in scope. See [[Intelligence/defence-landscape/Defence Cyber Certification|Defence Cyber Certification]].

The current requirements are NCSC's *Cyber Essentials: Requirements for IT Infrastructure v3.3* (April 2026), assessed through IASME's Danzell question set. They apply to assessment accounts created after 26 April 2026; an organisation with an account opened before then had six months to certify under the previous requirements.

## The five controls

- **Firewalls.** Block inbound connections you did not ask for. Every device used on a network you do not control, such as a home or public network, needs its software firewall on.
- **Secure configuration.** Remove accounts and software nobody uses, change default passwords, and turn off auto-run. A password, PIN or biometric must be needed to unlock a device, with protection against guessing: throttling, or locking after no more than 10 failed attempts.
- **Security update management.** Only licensed, supported software. Automatic updates on where possible. Install within 14 days of release any update that the vendor calls critical or high risk, that fixes a vulnerability scoring 7 or more on CVSS v3, or that comes with no severity given. NCSC recommends 14 days for every other update too, without requiring it.
- **User access control.** Accounts only for people who need them; a separate account for admin work; strong passwords; and multi-factor authentication where it is available. Sign-in to cloud services must always use multi-factor authentication.
- **Malware protection.** Anti-malware switched on and kept up to date, or application allow listing so only approved, signed applications run.

## What it does not cover

- **Backups.** NCSC strongly recommends them but they are not a technical requirement.
- **Disk encryption.** Not in the requirements. Do it anyway on laptops.
- **Asset management.** Not a specific control, though NCSC says it helps you meet all five.

## What is in scope, and the surprises

- **Phones and tablets used for work are in scope**, including personal devices that reach organisational data or services. A device used only for calls, texts and an authenticator app is out.
- **Cloud services that hold your data or run your services are in scope and cannot be excluded.** You are responsible for every control, even where the provider carries some of them.
- **Home working.** Home and remote devices used for the business are in scope. A router the company gives a worker is in scope; any other home router is out, so the software firewall on each device carries the firewall control. A worker on a corporate VPN sits behind the company firewall.
- **Exclusions.** Anything left out must be justified, with an explanation of how it is kept separate. Each legal entity in scope is listed with its name, address and company number.

A certificate covers a fixed certification period, not for ever. Renewing means a new assessment, on a new assessment account, against whatever requirements are current when that account is opened.

## April 2026: the first automatic fails

Two gaps now fail an assessment outright, whatever the other answers say:

1. **A cloud service without multi-factor authentication** where the service offers it. Check every account, admin accounts and old trial accounts included.
2. **A critical or high-risk update left longer than 14 days.** Two questions test this, A6.4 for operating systems and router and firewall firmware, and A6.5 for applications and their extensions.

Before you book, collect the multi-factor status of every account from each cloud admin console, and the dates updates went on.

Other changes in the same release:

- **Cyber Essentials Plus.** If the update-management sample test fails, you fix it and are retested on the original sample plus a new random one. A second failure revokes the self-assessment certificate underneath.
- **Point in time.** A certificate speaks to its issue date. Software out of support on that day fails.
- **The director's declaration** now accepts responsibility for keeping every control in place for the whole certification period.

## Keep the evidence as a dated trail

Because the declaration covers the whole year, keep evidence that the controls held all year, not only on assessment day. Keep it as a dated record you add to and never overwrite: screenshots, settings exports and device lists, each dated, and a short monthly check of the multi-factor status of every cloud account and the age of the oldest outstanding critical update. Renewal then becomes a matter of collecting what you already hold, and a prime's security questionnaire can be answered with evidence. The same record carries into Defence Cyber Certification, which asks for an annual attestation.

## Sources

- [NCSC: Cyber Essentials: Requirements for IT Infrastructure v3.3 (April 2026)](https://www.ncsc.gov.uk/files/cyber-essentials-requirements-for-it-infrastructure-v3-3.pdf)
- [IASME: Important update: changes to Cyber Essentials for April 2026 (12 February 2026)](https://iasme.co.uk/articles/important-update-changes-to-cyber-essentials-for-april-2026/)
- [MOD Defence Digital blog: One year of Defence Cyber Certification (8 May 2026)](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/)

## Related

- The `cyber-essentials-ready` skill hardens one computer against the five controls.
- [[Intelligence/defence-landscape/Defence Cyber Certification|Defence Cyber Certification]]
- [[Intelligence/defence-landscape/Founders Procurement Playbook|Founder's Procurement Playbook]]
- [[Resources/Ways of Working/Where Your Data Lives|Where Your Data Lives]]
