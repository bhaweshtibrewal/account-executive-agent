# Buying-role pieces, buyer evidence and reactivation

Every gap, count and window below is a parameter the user sets.

## One piece per buying role

A mid-market deal has several people, each with a different question. Write one short piece for each:

| Role (examples) | Their question | The piece answers |
|---|---|---|
| Finance head | what does it cost us and what does it save | the money picture in their terms |
| Operations head | will it slow my team down | how the work changes, step by step |
| Procurement | is the supplier safe to buy from | terms, records, what we do and do not promise |
| User | will this make my day easier | the two or three tasks it removes |
| Approver | what is the risk if this goes wrong | the stop rule and who is accountable |

Rules: a page or less each. Every fact has a source or is marked `[DATA_NEEDED]`. No customer names without written
consent. Copy is approved before any design.

## De-identified buyer-evidence list

Proof for a buyer is "organisations like yours already use this". Build it from the CRM pull:

1. Pull accepted records by buyer organisation type (for example "regional hospital group", "mid-sized
   manufacturer"), never by name.
2. For each type: how many times the product was accepted and of what kind.
3. Keep the pull and the script or query that made it, so the counts recompute.
4. Read the result back and spot-check a sample of rows against the CRM.
5. No cell may identify a customer. If a type has so few members that one could be guessed, merge it or leave it out.
   Unclear names are left out, never guessed.

## Reactivation play

For accounts that finished your sign-up or onboarding step but never started using the product.

| Step | When | Channel | What it says |
|---|---|---|---|
| 1 | day 0 | email from the named rep | what is ready for them and the one next step to start |
| 2 | after `chat_gap_days` | chat, only with opt-in | the same next step, two lines |
| 3 | after `second_touch_days` | email | one new reason or a short offer of help |

Rules: a named rep, not a team inbox. The copy names the next step. It never asks "why have you not started?". A reply
of any kind stops the play and the rep answers. Every message waits for the owner's yes. Check the current anti-spam
and chat platform rules for each recipient's country.
