# SCRIPT — Format Parity E5, "How do you test an agent?" (Terms made simple, episode 5)

**Voice:** Draft: Kokoro `af_heart` at speed 0.9, recorded on this Mac by `kit/make_voice.py`. Final: the series voice, once the user picks it.
**Voice direction:** Calm, curious, warm, like E1 to E4. The three exams as an even list; the names said clearly.
**The one idea:** an agent is tested with exams, called benchmarks, and the study uses three (plan doc, E5 row).
**Everyday comparison:** a driving test: the theory paper, a real drive, and directions that change on the way (plan doc, E5 row).
**Terms, checked against `../glossary.md`:** benchmark, BFCL, τ²-bench, StateCarry, reference.
**Facts, checked against `../../PREREGISTRATION.md`:** BFCL v4, a seeded, stratified subset of 216 items, with
relevance and irrelevance categories (Decision 10, §3.6). τ²-bench: 60 tasks, 20 each in retail, airline and telecom;
the customer is a Gemini user simulator at temperature 0; scoring is judge-free, on the final records (Decisions 4, 6,
10). StateCarry v2: 150 tasks; the final call needs three current values of one record, after the record was changed
and buried under filler turns (Decision 19, §3.6). A comparison uses only the items present for every config it
involves (§ analysis, "Data").
**Examples, not study items:** the weather and poem questions, the mug exchange, the Lisbon booking and its values.
**Spoken spellings:** "B-F-C-L" letter by letter; τ²-bench as "tau two bench"; StateCarry as "State Carry". The
captions show BFCL, τ²-bench and StateCarry (DISPLAY in scenes.py).

Each four-space-indented paragraph is one scene's narration; make_voice.py records it sentence by sentence.

---

## Line 1 — The question (Scene 1)

**Delivery:** Open, curious. The first sentence is on screen as the title, so no caption under it.

    How do you test an agent? With exams, called benchmarks: fixed tasks with known right answers, the same for every model.

## Line 2 — A driving test (Scene 2)

**Delivery:** Storytelling. The three parts as an even list.

    Our study uses three, a bit like a driving test: a theory paper, a real drive, and directions that change on the way.

## Line 3 — Exam one, the theory paper (Scene 3)

**Delivery:** Clear on "B-F-C-L". A small turn on "And when no tool fits".

    Exam one is the theory paper, called B-F-C-L. It checks tool calls, question by question: the right tool, with the right details. And when no tool fits, the right answer is none.

## Line 4 — Exam two, the real drive (Scene 4)

**Delivery:** Lively on the customer, then settle on "must come out right".

    Exam two is the real drive, called tau two bench. Another AI plays a customer who wants something done, like swapping an item in an order. The agent uses the shop's tools, and at the end, the shop's records must come out right.

## Line 5 — Exam three, the changing directions (Scene 5)

**Delivery:** The three changes evenly spaced. Slow down on "the latest details, not the old ones".

    Exam three is our own, called State Carry. In a long chat, a flight booking keeps changing: a new seat, a new date, a new booking code. Much later, the agent must check the traveller in with the latest details, not the old ones.

## Line 6 — Three exams, the same questions (Scene 6, the held frame)

**Delivery:** Steady. Let "exactly the same questions" land.

    Three exams, three skills: tool calls, a whole conversation, and memory. Every file in a comparison gets exactly the same questions, the reference too.

## Line 7 — Next time (Scene 7)

**Delivery:** Warm, an invitation. The question is on screen as the next title.

    Next time: a fair race. How do you give both engines the same start?
