---
type: guide
category: defence-landscape
status: active
created: 2026-11-28
last_reviewed: 2026-11-28
parent: "[[Intelligence/defence-landscape/Defence Landscape Index|Defence Landscape Index]]"
source: MOD Cyber Security Model guidance and Industry Security Notices, NCSC Cyber Essentials requirements, gov.uk
source-url: https://www.gov.uk/guidance/cyber-security-model
tags: [defence-landscape, uk-defence, security, cyber-essentials, compliance, readiness]
absorbs: [cas-0008]
---

# Security Readiness Ladder

This page is a guide to published rules as at 28 November 2026. It is not legal advice. Your contract, its Security Aspects Letter and GOV.UK outrank it.

A small firm does not become ready for MOD work in one push. Security readiness stacks in stages, and knowing what belongs to which year stops you buying year-four controls in year one, or finding year-one gaps at bid time. This page covers cyber, certification, people and premises. The business side (paperwork, governance, money, bidding) is in [[Intelligence/defence-landscape/Business Readiness Ladder|Business Readiness Ladder]].

The stages are MilUX's own suggested order, not an MOD timetable; the rules in each stage are the published ones cited. If you already supply MOD, the 31 December 2026 request for DCC Level 0 applies now, whatever your firm's age.

## Where MOD's security requirements for suppliers come from

MOD's own security manual, JSP 440, is not released outside Defence by default. A supplier's security requirements are set instead by ([ISN 2022/05](https://assets.publishing.service.gov.uk/media/62bd6ad78fa8f535a8578517/Release_of_JSP_440_to_Industry.pdf)):

- the government's security functional standard, GovS 007: Security;
- the contract, with any Security Aspects Letter;
- the DEFCONs and Def Stans the contract invokes, such as DEFCON 658;
- the Industry Security Notices published on [GOV.UK](https://www.gov.uk/government/publications/industry-security-notices-isns);
- for holders of Facility Security Clearance, List X Notices issued through a closed extranet.

If a contract needs access to JSP 440 itself, ask your contracting authority for a statement of the security requirements that apply.

## Before founding: design, not spend

- Read what [[Intelligence/defence-landscape/Cyber Essentials|Cyber Essentials]] asks, and choose IT and cloud services that can meet it, so the business is built for it rather than retrofitted. Cloud services that hold your data cannot be excluded from Cyber Essentials, and must use multi-factor authentication.
- Learn the vocabulary that arrives with contracts: DEFCON 658, Def Stan 05-138, [[Intelligence/defence-landscape/Defence Cyber Certification|Defence Cyber Certification]], and the [Government Security Classifications](https://www.gov.uk/government/publications/government-security-classifications).

## Year one: hygiene, then the badge

- Put the five Cyber Essentials controls in place for real: firewalls, secure configuration, security update management, user access control, malware protection.
- Add what Cyber Essentials does not require but you need: backups (NCSC strongly recommends them) and a short incident procedure.
- Aim to hold Cyber Essentials within the year.
- People: baseline checks (BPSS) for anyone who will handle sensitive material, signed confidentiality agreements, and basic security awareness. See [[Intelligence/defence-landscape/Security Clearance Primer|Security Clearance Primer]].
- Premises, if you work from home: sensitive documents and devices locked away when unattended, and work material kept away from family or flatmates.

## Years one to two: certify and formalise

- **Hold Cyber Essentials.** It sits under every MOD cyber requirement.
- **Defence Cyber Certification Level 0.** MOD has asked every industry partner to reach it by 31 December 2026. See [[Intelligence/defence-landscape/Defence Cyber Certification|Defence Cyber Certification]].
- **DEFCON 658.** A contract carrying it brings MOD's cyber risk assessment and a Supplier Assurance Questionnaire, and under version 4 of the Cyber Security Model the requirements cover your whole organisation's business-critical operations, whatever MOD data you hold ([Cyber Security Model](https://www.gov.uk/guidance/cyber-security-model); [ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf)).
- **Premises habits become written:** a visitor log, need-to-know access to project material, secure disposal, and a short facilities policy.
- **Hiring:** check whether roles will need Security Check (SC) and plan for the lead times in the [[Intelligence/defence-landscape/Security Clearance Primer|Security Clearance Primer]].

## Years two to four: Cyber Essentials Plus, cleared people, a named owner

- Move to Cyber Essentials Plus when a contract or a prime asks for it, keep Cyber Essentials renewed, and keep any DCC certificate current.
- Harden beyond the baseline: patching discipline, logging, NCSC good practice.
- Name someone, even part-time, as the person responsible for security: vetting records, any Security Aspects Letters ([ISN 2026/04, Security Aspects Letters and Contractual Security Conditions](https://www.gov.uk/government/publications/industry-security-notices-isns)), and incident reporting.
- Premises move from habits to systems: access control, alarms, periodic walk-throughs.

## Beyond four years: keep it up, and climb only when asked

- Certifications renewed, an information security management system (ISO 27001 if your market values it), monitoring, and re-vetting as people change.
- Facility Security Clearance (FSC, formerly List X) and SECRET handling sit at the top. They follow from contracts: FSC is needed when your organisation will hold classified material at its own site. See [[Intelligence/defence-landscape/Security Clearance Primer|Security Clearance Primer]].
- Do not climb a rung no customer has asked you to stand on.

## Sources

- [MOD: Release of JSP 440 to Industry (ISN 2022/05)](https://assets.publishing.service.gov.uk/media/62bd6ad78fa8f535a8578517/Release_of_JSP_440_to_Industry.pdf)
- [MOD: Industry Security Notices](https://www.gov.uk/government/publications/industry-security-notices-isns)
- [MOD: Cyber Security Model](https://www.gov.uk/guidance/cyber-security-model)
- [MOD: ISN 2026/01](https://assets.publishing.service.gov.uk/media/69cba74d69dd81b3f213c618/ISN_2026-01_Update_to_DEFSTAN_05-138__Issue_4___covering_narrative-Clarification_to_Cyber_Security_Model_scope.pdf)
- [NCSC: Cyber Essentials requirements v3.3](https://www.ncsc.gov.uk/files/cyber-essentials-requirements-for-it-infrastructure-v3-3.pdf)
- [GOV.UK: Government Security Classifications](https://www.gov.uk/government/publications/government-security-classifications)

## Related

- [[Intelligence/defence-landscape/Business Readiness Ladder|Business Readiness Ladder]]
- [[Intelligence/defence-landscape/Security Clearance Primer|Security Clearance Primer]]
- [[Intelligence/defence-landscape/Cyber Essentials|Cyber Essentials]]
- [[Intelligence/defence-landscape/Defence Cyber Certification|Defence Cyber Certification]]
