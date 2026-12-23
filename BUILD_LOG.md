# Build log, 23 December 2026

This is a summary written with Claude after the work. It is not the conversation itself. The full Claude conversation is submitted separately.

## Who did what
- **Sanjana:** created the Bolna agent, pasted the prompt and the four tools, entered the Mesa key, and set the direction: English only, a warm Namaste opening, no transfer, no Telegram message, a human follow-up at the end, and re-asking whenever speech is unclear.
- **Claude:** drafted the prompt, tool descriptions, test cases, README, one-page note and pitch deck, adjusted the agent settings in Bolna, and ran the chat tests.

## Decisions
| Decision | Reason |
|---|---|
| Verify with PNR and last name before saying anything | Stops booking details reaching the wrong person |
| Read the flight back and wait for a clear yes | "Maybe the morning one" must not change a booking |
| Rebook or refund, never both | Required by the brief |
| Human follow-up in place of a live transfer | Sanjana's choice. The brief lists Transfer Call, so this is a known gap |
| No Telegram message | Sanjana's choice. The sandbox lists no notify endpoint |
| Temperature 0.2, 250 tokens a reply | Steady wording and short replies |
| Endpointing 350 ms | Gives passengers time to spell a PNR |
| Stay on GPT-4.1 mini | It passed the tests. Bolna retires it on 31 December 2026 |

## What went wrong and how it was fixed
1. The hangup rules were pasted into the main prompt. They were moved to Bolna's hangup setting.
2. After two failed matches, Asha promised to connect a colleague, but no transfer existed. Her ending was changed to a human follow-up and retested.
3. After the wording was made more polite, she asked passengers to confirm a last name they had just given. The rule was tightened. She still double-checked one unusual PNR.
4. In Hindi, Asha dropped the letter K because "के" is also a common word, then miscounted the PNR. Both prompts now say "के" is K, and the booking tool checks the PNR in place of counting. The Hindi booking then passed in chat.
5. Fix 4 also removed the letter check, and two voice calls failed when P was heard as B. Asha now reads the PNR back with city names before searching. Passed in chat.
6. Voices: Angelica for English. Hindi moved from Damini to Anika (Polished, Soft and Clear) at 0.75 speed because it sounded rushed. The Hindi speaker is called Mandira.
7. She interrupted a PNR given in pieces, so the pause before she replies went from 350 to 700 ms.
8. Background voices stopped her and switched her to Hindi. Noise cancellation is on, she needs 5 words to stop speaking, and language changes only on request.
9. A Hindi call ended with a transcription error, so Hindi moved from Syl to Deepgram.
10. Hindi was removed at the end. It caused language mixing, dropped letters and cut-off calls, no full Hindi voice call had finished, and the brief does not ask for it.

## Not done yet
Tests T13 (tool error) and T14 (slow tool).
