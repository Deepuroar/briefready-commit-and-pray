# BriefReady

**Clarity Before Commitment.** BriefReady turns a vague client request into a structured project brief, showing what is **confirmed**, what is **unclear** and what is **missing** before work starts.

**Team:** Commit and Pray · Dronacharya College of Engineering
**Round:** 3 (Final Build)

| Link | URL |
|---|---|
| Live project | https://deepuroar.github.io/briefready-commit-and-pray/ |
| Source code | https://github.com/Deepuroar/briefready-commit-and-pray/ |
| Updated project PDF | https://drive.google.com/file/d/1FM_i8CUXUWsHkfhr4AwTZMguOwaBhyRM/view?usp=sharing |

## The problem

Clients often don't know what to specify, so developers start work on guesses. BriefReady is for freelancers, small development teams, project managers and clients who want to agree on scope first.

## The three major improvements

### 1. Project Readiness Score
A weighted 100-point score with a note for each category.

| Category | Points |
|---|---|
| Scope and deliverables | 25 |
| Features and functionality | 20 |
| Deadline and budget | 20 |
| Content and responsibilities | 15 |
| Target audience | 10 |
| Hosting and maintenance | 10 |

80 and above is High readiness, 50 to 79 is Moderate, and below 50 is Low. The score measures how complete a request is, based on our rules. It does not predict project success.

### 2. Request comparison
Paste the original request and the client's follow-up to see what was **added**, **resolved**, **unchanged** and **still missing**, with the change in readiness score. Comparison runs in the browser.

### 3. PDF and DOCX export
Export the full report, brief, checklist or questions.

- **DOCX:** downloads directly. Without a backend, the page generates the file itself.
- **PDF:** downloads from the backend when one is connected. Otherwise the browser's print dialog opens; choose **Save as PDF**.

## Other improvements since Round 2

- Ten-section editable project brief (previously five).
- Approximate amounts such as "around ₹50,000" are flagged as unclear.
- Budget evidence is no longer cut off at a comma (`₹30,000` stays whole).
- Long questions and tasks wrap instead of being hidden in one-line boxes.
- Duplicate quote marks in evidence lines are fixed.
- Checklist progress bar.
- Editable clarification email, with copy and open-in-email-app buttons.
- Project history saved in the browser.
- Character and word counter, input guidance, light/dark toggle and mobile menu.

## How to use

1. Paste a client message, or choose a sample.
2. Select **Analyse Request**.
3. Review the Readiness Score and the Confirmed, Unclear and Missing items.
4. Edit the brief, checklist and questions.
5. Generate the clarification email, export the documents, or save the project.
6. When the client replies, compare the two versions.

## Technical details

| Part | Implementation |
|---|---|
| Interface | HTML5 and CSS3, responsive layout |
| Logic | Plain JavaScript, no frameworks or libraries |
| Analysis | Regular expressions and word lists (English) |
| DOCX fallback | Small ZIP/XML generator written in JavaScript |
| Storage | `localStorage` for history, theme and backend URL |

**Flow:** input validation → analysis → evidence check → readiness score → editable outputs → export.

**Evidence rule:** a confirmed item must quote a phrase that exists in the client's request.

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Connection check |
| `POST /api/analyze` | Analyse `{ "projectDescription": "..." }` |
| `POST /api/export-pdf` | Return a PDF from `{ "title", "brief" }` |
| `POST /api/export-docx` | Return a DOCX from `{ "title", "brief" }` |


## Testing notes

Run on 12 December 2026 with a script-driven headless Chromium browser, opening the HTML file directly with backend.

| Test | Result |
|---|---|
| Vague website sample | Pass: 1 confirmed, 4 unclear, 9 missing; score 26 |
| Mobile app sample | Pass: 7 confirmed, 3 unclear, 6 missing; score 68 |
| Logo sample | Pass: asks about formats, not pages; score 38 |
| Deadline and budget detection | Pass: full phrases captured |
| Empty and very short input | Pass: rejected with a message |
| Meaningless text | Pass; score 0 |
| Sample comparison | Pass: score 26 → 81 |
| Add and delete checklist items and questions | Pass |
| Copy brief, checklist, questions, full report | Pass |
| DOCX download (browser fallback) | Pass: file opens with a DOCX library |
| PDF fallback | Pass: print dialog is requested (saved PDF not inspected) |
| Email generation | Pass |
| Save, reload and reopen a project | Pass |
| 360 px and 768 px widths | Pass: no horizontal scrolling |


## Known limitations

- **Repeated mentions can be over-flagged.** In "I need a website with login. The login must use email.", the second sentence is marked too vague.
- Rules match words and patterns, not meaning.
- English only.
- History stays in one browser and is not synced.

## Changes from the original plan

| Original plan | What we built | Why |
|---|---|---|
| Flask and NLP/AI analysis (Round 1) | Browser rules, with an optional backend connection | The core workflow works without a server |
| Five-section brief (Round 2) | Ten-section brief | Covers timeline, budget, responsibilities and pending decisions |
| PDF and DOCX export  | Added, with browser fallbacks | Makes briefs easy to share |

## Team contributions

| Member | Role |
|---|---|---|
| Deepansh (Team Leader) | Frontend and requirement analysis |
| Dharna | Backend and testing |
