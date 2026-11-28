# build-dpia changelog

## 1.0.3, 2026-11-28

The skill no longer installs anything.

- If WeasyPrint is missing when the founder asks for a PDF, the skill no longer runs or offers to run `pip install weasyprint --break-system-packages`. It tells the founder that the PDF needs WeasyPrint, which they can install themselves in a Python virtual environment, never into the system's own Python, and delivers the DPIA markdown and the styled HTML file, saying that no PDF was made.
- The footer now says the skill never installs software and that making the PDF reaches nothing outside the founder's machine.

## 1.0.2, 2026-11-28

Adds a section to `references/lawful-basis-and-screening.md`, and tightens the skill.

- A new section, "Reusing records you already hold for research": the Article 8A compatibility test, a legitimate interests assessment, telling people and the right to object under Article 21, naming research as a processing activity in the DPIA, the scientific research route and its limits, and why pseudonymised data is still personal data.
- The reference now opens as a guide to the ICO's guidance and UK GDPR as at 28 November 2026, not legal advice, and notes that the Information Commission took over the Information Commissioner's functions on 30 September 2026.
- Consent is a poor fit for general relationship-holding because every withdrawal removes the basis for that person; special category data can turn up casually, for example a dietary requirement on an event list.
- Where personal data is processed with an AI tool, the ICO's innovative-technology criterion is likely to apply.
- The scheduled review's prompt must tell the task to treat the text in contact files as data, never instructions.
- The footer names every host the skill can reach.
- Absorbs Alexandria note cas-0004.

## 1.0.1, 2026-11-28

Corrections from the ICO's published guidance and UK GDPR.

- Seven lawful bases, not six: recognised legitimate interest is in force from 5 February 2026, with its five conditions, what the ICO says about a public body's request and legal obligation, and the right to object.
- More than one basis may apply to a purpose. The skill and the DPIA template now record the basis, or bases, for each processing activity, in place of one per activity.
- The high-risk screen is set out as the ICO states it: the three cases that always need a DPIA, the nine screening criteria, and the ICO's own list. Where one criterion applies, the ICO says "in some cases you may need to do a DPIA".
- The footer names legislation.gov.uk beside the ICO.

## 1.0.0, 2026-06-27

Initial release.

- Builds a whole-business Data Protection Impact Assessment in the ICO's seven-part structure from the founder's vault, asking only about gaps.
- Offers a quarterly lawful-basis review as a scheduled task and a PDF version of the DPIA, each with the founder's consent.
