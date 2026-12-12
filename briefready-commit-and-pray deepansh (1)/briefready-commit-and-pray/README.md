# BriefReady: Clarity Before Commitment

Paste a vague client request and get an editable draft project brief. BriefReady separates what the client **confirmed** from what is **unclear** and what is **missing**, quotes the original request, and produces a deliverables checklist and the questions to put back to the client.

**CodeAstra India 2026, Round 2 (The Build)** | Team **Commit and Pray** | Dronacharya College of Engineering

- **Live demo:**  https://deepuroar.github.io/briefready-commit-and-pray/
- **Source code:** https://github.com/Deepuroar/briefready-commit-and-pray/

## The problem

Clients send requests like *"I want a modern website for my business. Make it simple and complete it ASAP."* Words such as "modern", "simple" and "ASAP" mean different things to different people, and deadlines, pages, content and the definition of done are never stated. Developers start work on guesses, which leads to rework and disagreements.

## How to use it

1. Open the live demo (no login, install or setup).
2. Paste a client message, or click an example: **Website**, **Mobile app** or **Logo**.
3. Click **Analyse request**.
4. Read the results, then edit the brief, checklist and questions.
5. Use the **Copy** buttons to copy each part, or **Copy everything**.

## What it produces

| Output | Description |
|---|---|
| Confirmed / Unclear / Missing counters | Live counts for the request |
| Original request, marked | Confirmed phrases and vague wording highlighted in the client's own text |
| How each sentence was heard | Every sentence tagged Clear, Partly clear, Vague or Too vague |
| What we found | Three columns with the evidence quote or the reason for each item |
| Draft project brief | Five sections, original request quoted, fully editable |
| Deliverables checklist | Tick, edit, add and remove items |
| Client questions | High / Med / Low priority, editable, quote the client's own words |

## Core rule: never present assumptions as facts

An item is only **Confirmed** if its exact phrase is found in the client's request, otherwise it is dropped. Anything not mentioned is listed as **Missing**, never guessed. Vague words are flagged, not interpreted.

## Technology

HTML5, CSS3 and plain JavaScript in a single file (`index.html`). The page runs entirely in the browser with a rule-based fallback. When the Flask backend is available on port `5001`, it uses `/api/analyze` for Gemini-assisted analysis and `/api/export-docx` for server-generated Word documents. Project history and theme preferences are stored only in browser `localStorage`.

## NLP techniques used (rule-based)

- Sentence segmentation and per-sentence classification
- Regular-expression extraction of deliverables, quantities, deadlines, budgets, features, platforms, audience and content ownership
- Lexicon-based detection of vague wording (13 word groups, such as style, time, cost, buzzwords, hedging)
- Typo-tolerant matching using edit distance (Levenshtein)
- Negation handling ("no login" is recorded as excluded)
- Business-type detection (for example restaurant, school, clinic) to add context questions
- Missing-decision checks across up to 13 topics, adapted for creative requests such as logos

This is classical, rule-based NLP. It is **not** machine learning or an AI model.

## Code layout

Everything is in `index.html`, inside the `<script>` tag:

- `R`, `VG`, `MISS`, `DOM`: the pattern tables, vague-word groups, missing-decision topics and business types
- `analyse(text)`: the analysis pipeline
- `briefText`, `ckText`, `qText`: build the brief, checklist and questions
- `draw`, `drawCk`, `drawQ`, `marked`: render the results and highlighting
- Event handlers at the end: editing, adding, deleting and copying

## Known limitations

- English only
- Rule-based, so it cannot understand meaning; a vague idea phrased in words outside its lists may be missed
- The missing-decision questions come from a fixed set of topics
- Nothing is saved; refreshing the page clears the results

## Planned for Round 3

1. **AI layer with a Flask backend:** a language model reads the request and writes questions specific to it, validated against a fixed JSON format and the exact-quote check, with the current rules as fallback.
2. **Request comparison:** compare an updated client message with the first one to show what is new, resolved or still open.
3. **Readiness score and export:** a project readiness score with reasons, and PDF and DOCX export of the brief, checklist and questions.

## Team

- **Deepansh** (Team Leader): frontend and requirement analysis
- **Dharna**: backend and testing
