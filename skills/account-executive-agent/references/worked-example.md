# Worked example: one deal, end to end

Everything here is invented. Company A is a fictional logistics firm with about 120 staff. The contact is "Ops lead"
(id c-101). The deciding person is "Finance head" (id c-102). Our product is a generic workflow tool.

## 1. Pre-call research (from the checklist)

- Their site: they run regional freight with a small finance team.
- Recent public news: they opened a second depot last quarter (link to their own news page).
- Contact's public role: head of operations.
- Earlier notes: a sign-up form that says "invoice chaos".

## 2. Call brief (day before)

```
Account: acct-014  ·  Contact: c-101, Ops lead  ·  Source: sign-up form
What they do: regional freight, two depots
Where we think we fit: moving supplier invoices from email into the ledger, done by hand today
Scorecard so far: S1 1 ("invoice chaos") · S2 0 · S3 0 · S4 0 · S5 0 · S6 0
Questions to ask: what happens to an invoice today? who signs off a new tool? what changes after the new depot?
Show: the sales engineer's ten-minute demo of the email-to-ledger flow
Do not say: prices, untested ledger integrations, customer names
Next step to ask for: a call with the finance head
Risks: the second depot may have its own process
```

## 3. Call notes (same day)

- "We retype about 400 invoices a month and two people lose every Friday to it." (S1 2, S2 2)
- "Finance head signs anything over a small budget. She wants to see it work first." (S3 1)
- "The new depot doubles the invoices by spring." (S4 2)
- "A good month is one where nobody retypes an invoice."
- (my read) The ledger is a common one. Integration is documented but not tested by us. Sent to the sales engineer.
- Unanswered: "Do you keep copies of our invoices?" Owner: sales engineer, from the privacy page.

Scorecard after the call: S1 2, S2 2, S3 1, S4 2, S5 1, S6 1. Total 9, but S3 and S6 are below 2. No trial yet.

## 4. Follow-up draft (under 150 words, for approval)

> Thanks for walking me through the Friday invoice run. You said a good month is one where nobody retypes an
> invoice, and the new depot doubles them by spring. Our privacy page answers your copies question in section 4 (link). Could we
> book 30 minutes with your finance head next Tuesday to agree what a two-week trial must prove?

## 5. After the second call

Finance head said: "If it handles last month's 400 invoices with fewer than 10 fixes, we continue." S3 and S6 move to
2. Stage moves to Trial proposed.

## 6. Trial proposal (one page)

```
Workflow tool trial: two weeks
For: acct-014
1. The work: supplier invoices from email into the ledger, where today "two people lose every Friday".
2. Success means: "last month's 400 invoices with fewer than 10 fixes".
3. Setup: they forward one mailbox; we connect a test ledger copy.
4. Who takes part: Ops lead (day to day) and Finance head (decides). Their IT contact for access.
5. Rhythm: kickoff, a half-hour midpoint check, a 45-minute final review.
6. How we judge it: fix count from the tool's own log.
7. Not promised: perfect extraction or any saving figure.
8. Cost: the owner will follow up on pricing directly.
```

Mutual action plan:

| Step | Their owner | Our owner | When |
|---|---|---|---|
| Mailbox forwarding on | IT contact | Sales engineer | Day 1 |
| Kickoff | Ops lead | Account executive | Day 1 |
| Midpoint check | Ops lead | Account executive | Day 7 |
| Final review | Finance head | Account executive | Day 14 |

## 7. Outcome

Trial result: 400 invoices, 7 fixes. Finance head: "Continue." Outcome note written. Pricing question routed to the
owner. Hand-off sent to the customer success manager.

Had it failed, the lost note would hold the reason in their words and what would reopen it. It would set a check-back
date. No win-back sequence would start without a person's yes.

## Account plays for the same invented deal

**Buying-role pieces.** Four pages: the finance head (what the trial costs in staff time), the operations head (how
the dispatch step changes), procurement (records and what is not promised) and the user (three tasks removed). Two
facts were marked `[DATA_NEEDED]` until the sales engineer confirmed them.

**Buyer-evidence list.** The CRM pull gives 31 accepted records across five organisation types. One type had a single
member, so it was merged into "other". The counts were recomputed from the saved query and 6 rows were spot-checked.

**Reactivation.** 9 invented accounts were set up but never started. Gaps set by the owner: chat after 3 days, a
second email after 10. Each step names the next step ("book the 20-minute setup call"). Two replied and the play
stopped for them.
