# late-payment-reminder changelog

## 1.2.0, 2026-11-29

The skill now uses the base rate the law fixes for the debt, and asks for the due date to find it. Changes from an independent safety audit.

- Statutory interest is 8% over the Bank of England base rate in force on the 30 June or 31 December before interest starts to run ([the Rate of Interest Order 2002, article 4](https://www.legislation.gov.uk/uksi/2002/1675/article/4/made)), not today's rate. The skill asks for the due date, works out that reference date, reads the rate in force on it from the Bank of England's table of changes, and names the date in each draft. Earlier versions used the rate on the day of drafting.
- The due date replaces "days overdue" as the fourth input, and the skill asks for it if it is missing.
- The skill asks whether the contract sets its own late payment rate. A contract rate that is a substantial remedy replaces statutory interest (sections 8 and 9 of the 1998 Act); the drafts then show interest under the contract, do not cite the Act, and leave out the statutory recovery costs unless the contract provides for them. A very low rate can be void, so the skill tells the user to take advice.
- It drafts first even when asked to "send a reminder", and sends only after the user has seen the final text, confirmed the recipient and said to send it.
- It says it is not legal or tax advice.
- On VAT and the fixed recovery sum it now says that we found no HMRC guidance, and to confirm with an accountant before adding VAT to it.
- Dashes removed from headings, subject lines and fee lines.

## 1.1.0, 2026-11-28

Adds a reference page on the late payment rules, and corrects the VAT shown in the drafts. From this release the skill carries a version number.

- A new reference page, `references/late-payment-rules.md`: when a payment is late, statutory interest with GOV.UK's worked example, how a contract rate replaces it, the fixed debt recovery costs, what each of the three letters contains, keeping a record of how late each client pays, and the Commercial Payments Bill, which as at 28 November 2026 is in Parliament and not yet law. The skill points to it.
- The drafts no longer show "(+VAT)" on the statutory interest or on the fixed recovery fee. HMRC treats interest for late payment as compensation outside the scope of VAT ([VATSC06810](https://www.gov.uk/hmrc-internal-manuals/vat-supply-and-consideration/vatsc06810)); we found no HMRC guidance on the fixed sum, so the skill shows no VAT on it and tells the user to confirm with their accountant if it matters to them.
- Adds a `version` field and a `manifest.json`.
- Absorbs Alexandria note cas-0007.

## 1.0.0, June 2026

Initial release, shipped without a version number.

- Drafts three escalating reminders for an overdue UK business-to-business invoice: a first reminder, a second reminder and a final notice before recovery action.
- Calculates statutory interest at 8% plus the Bank of England base rate, fetched at the time of use, and the fixed debt recovery fee for the size of the debt.
- Drafts in the chat only; sends nothing unless the user asks.
