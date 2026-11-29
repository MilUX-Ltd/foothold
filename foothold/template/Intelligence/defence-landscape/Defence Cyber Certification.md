---
type: guide
category: defence-landscape
status: active
created: 2026-11-28
last_reviewed: 2026-11-28
review_by: 2027-01-31
parent: "[[Intelligence/defence-landscape/Defence Landscape Index|Defence Landscape Index]]"
source: MOD Cyber Security Model guidance and Industry Security Notices, gov.uk; MOD Defence Digital blog
source-url: https://www.gov.uk/guidance/cyber-security-model
tags: [defence-landscape, uk-defence, cyber, dcc, defcon-658, compliance]
absorbs: [cas-0011]
---

# Defence Cyber Certification

> **Position due to change.** This page describes the position as at 28 November 2026, a month before MOD's requested date of 31 December 2026. It must be reviewed in January 2027. Before relying on it, check the [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model) and the [Industry Security Notices](https://www.gov.uk/government/publications/industry-security-notices-isns) for anything newer.

This page is a guide to published rules. It is not legal advice. Your contract, its Security Aspects Letter and GOV.UK outrank it.

## What MOD has asked

In a post published on 8 May 2026, MOD's Director of Cyber Defence and Risk said all industry partners had recently been asked to achieve Defence Cyber Certification at Level 0 by 31 December 2026, including Cyber Essentials for the relevant business-critical systems in scope ([Defence Digital blog, 8 May 2026](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/)).

That is a request, not a contract term. What binds you is your contract. The direction is clear all the same:

- MOD's Cyber Security Model guidance says DCC will be specified as a condition under tender ([Cyber Security Model](https://www.gov.uk/guidance/cyber-security-model)).
- The interim covering text for Def Stan 05-138 Issue 4 says "It is anticipated that Level 0 certification will become a baseline requirement for Defence suppliers" ([ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf)).

For a small firm the request will most likely arrive as a question from a prime.

## The frame: Cyber Security Model version 4

- **Since 3 December 2025**, new MOD cyber risk assessments, and the Supplier Assurance Questionnaires (SAQs) that answer them, use version 4 of the Cyber Security Model, under DEFCON 658 ([ISN 2025/07, 26 November 2025](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf)).
- **The controls** for each level are in Def Stan 05-138 Issue 4 (May 2024). Def Stans are Crown copyright, copying only as agreed with UK Defence Standardization, so read the standard itself through [GOV.UK](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4) rather than relying on copies.
- **The scope is the whole organisation's business-critical operations**, across the supplier as a single legal entity, whatever the work and whatever MOD data you hold. Where those operations rely on third-party services, such as cloud or a managed service provider, you must still show the controls are met ([ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A).
- **Four Cyber Risk Profile levels**, set by MOD's risk assessment for each contract (ISN 2026/01, Annex A):

| Level | Name | Assigned where assessed cyber risk is |
|---|---|---|
| 0 | Basic | very low |
| 1 | Foundational | low to moderate |
| 2 | Advanced | high |
| 3 | Expert | substantial |

A supplier with several contracts at different levels keeps certification at the highest; a higher level satisfies all lower ones.

## How DCC is accepted

ISN 2026/02 (30 March 2026) instructs MOD buyers that a supplier holding current, valid DCC certification at a level equal to or above the contract's level meets the Def Stan 05-138 control requirement under DEFCON 658. A Level 3 certificate satisfies Levels 0, 1 and 2 ([ISN 2026/02](https://assets.publishing.service.gov.uk/media/69cba72ba60a12ca3913c610/ISN_2026-02_Use_of_Defence_Cyber_Certification__DCC__as_assurance_of_control_requirements_under_DEFCON_658.pdf)).

One caution. MOD's Cyber Security Model guidance, last updated 6 March 2026, says "Suppliers with a valid DCC certificate are not yet exempt from completing elements of the SAQ". Expect to answer the questionnaire and use the certificate as the evidence behind your answers ([Cyber Security Model](https://www.gov.uk/guidance/cyber-security-model)).

DCC is MOD's way of independently evidencing compliance with the Cyber Security Model. IASME runs it, and certification is done by certification bodies IASME appoints. Certification can be obtained whether or not you hold a defence contract today, and covers only the legal entity assessed unless a group arrangement is approved ([ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf), Annex A; [Defence Digital blog](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/)).

## What Level 0 asks

MOD's Level 0 questionnaire preview (version 1.0, December 2025) asks:

- the number of people in the organisation, the name of the head of cyber security, and the best email address for the cyber security function;
- **Cyber Essentials**: whether you hold it for the required scope, and whether you commit to keeping it for the life of any contract;
- **data security**: whether you have documented policies and procedures for complying with UK GDPR;
- **resilience**: whether you have assessed how resilient your systems must be to cyber attack and system failure, and built that resilience in.

In a small firm the head of cyber security can be a named director, and the address should be a mailbox someone reads. The data security question asks for documented policies and procedures for complying with UK GDPR; a DPIA, where your processing needs one, is part of that evidence, not all of it (the `build-dpia` skill builds one). For resilience, a short statement of what must keep working and how fast it must come back, and one restore you have actually tested, dated.

Source: [CSM SAQ Level 0 preview](https://assets.publishing.service.gov.uk/media/69b00967671a8a924c83ef44/CSM_SAQ_Level_0_for_GOV.UK.pdf). IASME publishes applicant guides that go control by control.

## How the request reaches you: the prime

- A prime runs a risk assessment for your subcontract, which gives a Cyber Risk Profile level and a Risk Assessment Reference. You answer the SAQ against that reference in MOD's online Supplier Cyber Protection Service.
- On an existing contract, the prime must first receive its own version 4 Cyber Risk Profile level and Risk Assessment Reference from MOD before it can flow anything down to you.
- If you cannot yet meet the requirements, you submit a Cyber Improvement Plan saying when you will comply, or why you cannot.
- On a contract with DEFCON 658 you complete a new SAQ on each anniversary of the contract award, within a month of it.

Source: [Cyber Security Model](https://www.gov.uk/guidance/cyber-security-model); [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf).

If a prime asks a small subcontractor for a higher level on the Level 0 timetable, MOD's own line is that where higher levels are needed further down the supply chain, "these should be scheduled for delivery after 31 December 2026" ([Defence Digital blog, 8 May 2026](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/)).

## A dated plan

A plan a prime can rely on has a date on every line, worked back from the date the prime needs.

1. **Scope statement.** The operations the business cannot run without, the systems and services under them (cloud and managed services included), which touch the internet, and why anything is left out.
2. **Cyber Essentials to match.** Check that your Cyber Essentials scope covers that scope, and note the certificate's expiry; Level 0 asks you to commit to keeping it for the life of the contract. See [[Intelligence/defence-landscape/Cyber Essentials|Cyber Essentials]].
3. **Book a certification body early**, before your evidence is finished.
4. **The other two controls.** Documented UK GDPR policies and procedures, with a DPIA where one is needed; a resilience statement with one tested restore, dated.
5. **Named owners.** The head of cyber security and the monitored address.
6. **A written answer to the prime** with those dates and the expected certificate date. If you cannot meet the prime's date, say so now with the dates you can meet; the Cyber Improvement Plan exists for that case.

Several clocks now run side by side: the Cyber Essentials renewal, the DCC annual attestation and three-yearly recertification, and on DEFCON 658 contracts the SAQ on each award anniversary. Put them in one calendar with an owner each.

## Sources

- [MOD: Cyber Security Model (updated 6 March 2026)](https://www.gov.uk/guidance/cyber-security-model)
- [MOD: Industry Security Notices](https://www.gov.uk/government/publications/industry-security-notices-isns), including ISN 2025/07, ISN 2026/01 and ISN 2026/02
- [MOD: CSM SAQ Level 0 preview (v1.0, December 2025)](https://assets.publishing.service.gov.uk/media/69b00967671a8a924c83ef44/CSM_SAQ_Level_0_for_GOV.UK.pdf)
- [MOD Defence Digital blog: One year of Defence Cyber Certification (8 May 2026)](https://defencedigital.blog.gov.uk/2026/05/08/one-year-of-defence-cyber-certification-building-stronger-cyber-resilience-together/)
- [MOD: Def Stan 05-138 Issue 4 (GOV.UK publication page)](https://www.gov.uk/government/publications/cyber-security-for-defence-suppliers-def-stan-05-138-issue-4)

## Related

- [[Intelligence/defence-landscape/Cyber Essentials|Cyber Essentials]]
- [[Intelligence/defence-landscape/Founders Procurement Playbook|Founder's Procurement Playbook]]
- The `eligibility-check` skill asks whether a tender's cyber level is within reach.
