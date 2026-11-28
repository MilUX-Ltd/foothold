# Lawful basis and DPIA screening

Plain-English reference for the `build-dpia` skill. Source: ICO guidance on lawful basis and on DPIAs (https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/).

## Lawful basis: seven in law, four in daily use

UK GDPR Article 6 has seven lawful bases. You must identify the basis for each purpose before you start, and more than one may apply: the ICO says "You might consider that more than one basis applies to your purpose", and if so you identify and document all of them ([ICO: a guide to lawful basis](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/)). For most founders, four do the work:

- **Legitimate interests.** You process the data because it is in your genuine business interest and that interest is not overridden by the person's rights. The usual basis for holding business contacts, prospects and network relationships, including details gathered from public sources. Needs a short balancing judgement (a legitimate interests assessment).
- **Consent.** The person actively opted in to a specific use, for example a newsletter sign-up. Must be freely given and withdrawable. The right basis for marketing to people who subscribed; a poor fit for general relationship-holding.
- **Contract.** Processing is necessary to deliver a contract with the person, or to take steps before one. Clients, associates, contractors, suppliers you transact with.
- **Legal obligation.** The law requires the processing, for example keeping accounting and tax records.

The other three rarely apply to a small firm:

- **Public task**: public bodies exercising official functions.
- **Vital interests**: protecting someone's life.
- **Recognised legitimate interest**, added by the Data (Use and Access) Act 2025 and in force from 5 February 2026 ([legislation.gov.uk](https://www.legislation.gov.uk/uksi/2026/82/regulation/2/made)). It covers five conditions the law has already judged to be in the public interest: (1) responding to a public body's request for its public task; (2) national security, public security and defence; (3) emergencies; (4) crime; (5) safeguarding. For these, no balancing test is needed, but the processing must still be necessary. For the first, the requester "must tell you that they need the personal information for their public task", and sharing remains your choice. If the law requires you to share, the ICO says "your lawful basis is legal obligation, not recognised legitimate interest". People keep the right to object ([ICO: recognised legitimate interest](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/recognised-legitimate-interest/)). A defence supplier answering a request from a public body may meet it; check the ICO page before using it.

If the founder processes **special category data** (health, race or ethnicity, religion, sexual orientation, political opinions, trade union membership, genetic or biometric data) they also need an Article 9 condition on top of the Article 6 basis. Flag this and tell them to take care; do not pick a condition for them without checking.

## How the CRM records it

The Foothold CRM records the basis on each contact two ways that must agree: a `lawful_basis:` frontmatter property and a matching `lb-*` tag (`lb-legitimate-interests`, `lb-consent`, `lb-contract`, `lb-legal-obligation`). See `Knowledge/tagging-policy.md`. The DPIA's lawful-basis section should be consistent with what the CRM holds.

## ICO high-risk screening

A DPIA is required where processing is likely to result in a high risk to individuals. Screen in three steps and record the result in Part 1 ([ICO: when do we need to do a DPIA?](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/when-do-we-need-to-do-a-dpia/)).

**1. The three cases that always need one.** Systematic and extensive profiling with significant effects; large-scale use of sensitive data; public monitoring.

**2. The nine screening criteria.** The ICO says that "In most cases, a combination of two of these factors indicates the need for a DPIA":

- Evaluation or scoring.
- Automated decision-making with legal or similarly significant effect.
- Systematic monitoring.
- Sensitive data or data of a highly personal nature.
- Data processed on a large scale.
- Matching or combining datasets.
- Data concerning vulnerable people.
- Innovative use or applying new technological or organisational solutions.
- Preventing people from exercising a right or using a service or contract.

**3. The ICO's own list.** Some kinds of processing need a DPIA on their own: denial of service based on automated decisions or special category data, large-scale profiling, data matching, targeting children or other vulnerable people, and risk of physical harm. Others need one when combined with any of the nine criteria: innovative technology (the ICO names AI and machine learning), biometric data, genetic data, invisible processing (where you decide telling people would take disproportionate effort), and tracking ([ICO: examples of processing likely to result in high risk](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/examples-of-processing-likely-to-result-in-high-risk/)).

Where only one criterion applies, the ICO says "in some cases you may need to do a DPIA if only one factor is present", and that doing one anyway is good practice.

## Tool prompt checklist

When asking the founder about tools that hold personal data, prompt across these categories so none is missed:

email and calendar; file storage; CRM; accounting; payments; e-signature and contracts; scheduling and booking; messaging; video and meeting capture or transcription; analytics; marketing and newsletters; AI-assisted tools; code or version control that mirrors data; and any sector-specific systems. For each, note what personal data it holds and whether it processes data outside the UK.

## Data-type prompt checklist

Identity and contact data; professional and relationship data; financial and payment data; content of communications; and the sensitive categories above (special category, criminal offence, children's). Ask specifically about the sensitive ones rather than assuming none apply.
