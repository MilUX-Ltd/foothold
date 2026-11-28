# late-payment-reminder changelog

## 1.1.0, 2026-11-28

Adds a reference page on the late payment rules, and corrects the VAT shown in the drafts. From this release the skill carries a version number.

- A new reference page, `references/late-payment-rules.md`: when a payment is late, statutory interest with GOV.UK's worked example, how a contract rate replaces it, the fixed debt recovery costs, what each of the three letters contains, keeping a record of how late each client pays, and the Commercial Payments Bill, which as at 28 November 2026 is in Parliament and not yet law. The skill points to it.
- The drafts no longer show "(+VAT)" on the statutory interest or on the fixed recovery fee. HMRC treats interest for late payment as compensation outside the scope of VAT ([VATSC06810](https://www.gov.uk/hmrc-internal-manuals/vat-supply-and-consideration/vatsc06810)); HMRC publishes nothing specific on the fixed sum, so the skill shows no VAT on it and tells the user to confirm with their accountant if it matters to them.
- Adds a `version` field and a `manifest.json`.
- Absorbs Alexandria note cas-0007.

## 1.0.0, June 2026

Initial release, shipped without a version number.

- Drafts three escalating reminders for an overdue UK business-to-business invoice: a first reminder, a second reminder and a final notice before recovery action.
- Calculates statutory interest at 8% plus the Bank of England base rate, fetched at the time of use, and the fixed debt recovery fee for the size of the debt.
- Drafts in the chat only; sends nothing unless the user asks.
