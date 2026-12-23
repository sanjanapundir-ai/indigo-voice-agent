# One-page note: IndiGo flight rebooking agent (Asha)

Sanjana Pundir, Cohort 4, Section A. Bolna agent ID: `fc76e540-dcb2-4f03-9713-771f45260a66`

## What it does
Asha calls a passenger whose IndiGo flight is cancelled. She checks the PNR and last name, explains the cancellation, offers up to three flights with free seats, and rebooks one or raises a refund. She acts only after a clear yes.

## Latency per turn (from Bolna Call History)
| Measure | Result |
|---|---|
| Median reply time | 559 ms |
| Worst reply time | 795 ms |
| Slowest step (hearing, thinking or speaking) | Thinking, median 432 ms |
| Voice calls and turns measured | 3 calls, 31 replies |

Reply time is thinking plus first sound. It leaves out transcription (about 40 ms) and the pause setting, which was 350 ms then and is 700 ms now so she does not interrupt.

## Cost per call
| Item | Amount |
|---|---|
| Bolna rate shown for this agent | $0.06 a minute |
| 3-minute call (estimate) | $0.18, about Rs 16 at Rs 90 to a dollar |
| Measured voice call | $0.19 average over 5 finished calls |

## Business case (estimates)
| | Per call |
|---|---|
| Human agents take every call | Rs 60 |
| Asha calls first (Rs 16), humans take 4 in 10 (Rs 24) | Rs 40 |
| Saving | Rs 20 |

At 1 lakh calls a month that is about Rs 20 lakh. A Rs 5 lakh setup is earned back after 25,000 calls. The Rs 60 is the low end of a vendor estimate of Rs 60 to Rs 130 (caller.digital, 2026). The 6 in 10 completion rate, call volume, setup cost and exchange rate are my assumptions.

**Buyer:** IndiGo's head of customer support. **Pilot:** four weeks on one route. **Go:** 6 in 10 calls finished without a human and no wrong bookings. **Stop:** any booking changed without a yes, or details shared with the wrong person.

## Tests
17 of 19 English test cases passed, 16 in chat and one by voice, after one fix. Not run: a forced tool error and a slow tool. Eight voice calls were tried to the end: five finished, two failed because P was heard as B, and one was cut off by a transcription error. Since then Asha reads the PNR back with city names and noise cancellation is on. Rebooking and refund then both passed by voice. Hindi was tried and removed because it was not reliable enough by voice. The brief does not ask for it.

## Known limits
- The safety rules are in the prompt. IndiGo's own system should enforce them too.
- English only.
- GPT-4.1 mini retires on Bolna on 31 December 2026, so the model must be changed and retested.
- No live transfer and no Telegram message. Asha says a human agent will reach out, and the request stays in the Bolna transcript.
