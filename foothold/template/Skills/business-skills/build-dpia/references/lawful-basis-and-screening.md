# Lawful basis and DPIA screening

Reference for the `build-dpia` skill. It is a guide to the ICO's published guidance and UK GDPR as at 28 November 2026, and not legal advice. The ICO's pages are canonical, and several are marked as under review after the Data (Use and Access) Act 2025. The Information Commissioner's functions passed to the Information Commission on 30 September 2026 ([GOV.UK](https://www.gov.uk/government/news/information-commission-succeeds-the-ico-as-uks-data-protection-regulator)); the guidance was still published at ico.org.uk on 28 November 2026.

## Lawful basis: seven in law, four in daily use

UK GDPR Article 6 has seven lawful bases. You must identify the basis for each purpose before you start, and more than one may apply: the ICO says "You might consider that more than one basis applies to your purpose", and if so you identify and document all of them ([ICO: a guide to lawful basis](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/)). For most founders, four do the work:

- **Legitimate interests.** You process the data because it is in your genuine business interest and that interest is not overridden by the person's rights. The usual basis for holding business contacts, prospects and network relationships, including details gathered from public sources. Needs a short balancing judgement (a legitimate interests assessment).
- **Consent.** The person actively opted in to a specific use, for example a newsletter sign-up. Must be freely given and withdrawable. The right basis for marketing to people who subscribed; a poor fit for general relationship-holding, because every withdrawal removes the basis for that person.
- **Contract.** Processing is necessary to deliver a contract with the person, or to take steps before one. Clients, associates, contractors, suppliers you transact with.
- **Legal obligation.** The law requires the processing, for example keeping accounting and tax records.

The other three rarely apply to a small firm:

- **Public task**: public bodies exercising official functions.
- **Vital interests**: protecting someone's life.
- **Recognised legitimate interest**, added by the Data (Use and Access) Act 2025 and in force from 5 February 2026 ([legislation.gov.uk](https://www.legislation.gov.uk/uksi/2026/82/regulation/2/made)). It covers five conditions the law has already judged to be in the public interest: (1) responding to a public body's request for its public task; (2) national security, public security and defence; (3) emergencies; (4) crime; (5) safeguarding. For these, no balancing test is needed, but the processing must still be necessary. For the first, the requester "must tell you that they need the personal information for their public task", and sharing remains your choice. If the law requires you to share, the ICO says "your lawful basis is legal obligation, not recognised legitimate interest". People keep the right to object ([ICO: recognised legitimate interest](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/a-guide-to-lawful-basis/recognised-legitimate-interest/)). A defence supplier answering a request from a public body may meet it; check the ICO page before using it.

If the founder processes **special category data** (health, race or ethnicity, religion, sexual orientation, political opinions, trade union membership, genetic or biometric data) they also need an Article 9 condition on top of the Article 6 basis. It turns up more casually than people expect: a dietary requirement on an event list can reveal health or religion. Flag this and tell them to take care; do not pick a condition for them without checking.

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

Where personal data is processed using an AI tool, the ICO's criterion on innovative use of technology, which names artificial intelligence and machine learning, is likely to apply, so one more criterion points to a DPIA. Where only one criterion applies, the ICO says "in some cases you may need to do a DPIA if only one factor is present", and that doing one anyway is good practice. A DPIA done at design time also answers the questions a prime's onboarding asks: what data, whose, where it flows, what protects it.

## Tool prompt checklist

When asking the founder about tools that hold personal data, prompt across these categories so none is missed:

email and calendar; file storage; CRM; accounting; payments; e-signature and contracts; scheduling and booking; messaging; video and meeting capture or transcription; analytics; marketing and newsletters; AI-assisted tools; code or version control that mirrors data; and any sector-specific systems. For each, note what personal data it holds and whether it processes data outside the UK.

## Data-type prompt checklist

Identity and contact data; professional and relationship data; financial and payment data; content of communications; and the sensitive categories above (special category, criminal offence, children's). Ask specifically about the sensitive ones rather than assuming none apply.

## Reusing records you already hold for research

Turning business records (CRM entries, emails, event notes) into research about your buyers and users is a new purpose for data collected for something else. Do the groundwork before the first batch runs.

1. **Run the compatibility test.** UK GDPR Article 8A lists what to weigh: any link between the original and new purpose; the context of collection, including your relationship with the people; the nature of the data, including special category and criminal offence data; the possible consequences for the people; and safeguards, for example encryption or pseudonymisation ([UK GDPR Article 8A](https://www.legislation.gov.uk/eur/2016/679/article/8A)).
2. **Write a legitimate interests assessment** with its purpose, necessity and balancing tests, and review it whenever a source changes.
3. **Tell people before you start**, including the people already in your records, and tell them they can object. Under Article 21, a person may object to processing based on public task, legitimate interests or recognised legitimate interest, and you must then stop unless you show compelling legitimate grounds that override their interests, or you need the data for legal claims ([UK GDPR Article 21](https://www.legislation.gov.uk/eur/2016/679/article/21)). Build an exclusion step that removes objectors before anything is read.
4. **Name research as a processing activity in the DPIA** before it runs at scale. Research built from business records usually meets two criteria at once (innovative technology where AI is used, and matching or combining datasets). If you decide telling people would take disproportionate effort, that is invisible processing, which the ICO lists separately.

**The scientific research route.** Since 5 February 2026, Article 8A treats further processing for scientific research as compatible with the original purpose when it is carried out under the research safeguards in Article 84B. "Scientific research" means research that "can reasonably be described as scientific", whether commercial or not ([UK GDPR Article 4](https://www.legislation.gov.uk/eur/2016/679/article/4)). Whether product or market research about your own buyers meets that test is not settled, and the ICO has consulted on updates to its guidance on the research provisions. Take advice before relying on this route.

**Two distinctions.** A participant agreeing to take part in research is research ethics, not consent as the lawful basis; if consent is the lawful basis, anyone can withdraw it at any time. And pseudonymised data is still personal data for whoever can re-identify it: UK GDPR defines pseudonymisation as processing personal data so that it "can no longer be attributed to a specific data subject without the use of additional information", provided that information is kept separately ([UK GDPR Article 4](https://www.legislation.gov.uk/eur/2016/679/article/4)). Pseudonymising first lowers the risk, which helps the balancing test, and leaves the processing inside UK GDPR.
