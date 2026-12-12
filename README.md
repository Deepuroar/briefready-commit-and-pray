# BriefReady

**Clarity Before Commitment.** BriefReady turns a vague client request into a structured project brief, showing what is **confirmed**, what is **unclear** and what is **missing** before work starts.

**Team:** Commit and Pray · Dronacharya College of Engineering  
**Round:** 3 (Final Build)

| Link                | URL |
| ------------------- | --- |
| Live project        | https://github.com/Deepuroar/briefready-commit-and-pray/blob/main/index.html |
| Source code         | https://github.com/Deepuroar/briefready-commit-and-pray/ |

## The problem

Clients often don't know what to specify, so developers start work on guesses. BriefReady is for freelancers, small development teams, project managers and clients who want to agree on scope first.

## The three major improvements

### 1. Project Readiness Score

A weighted 100-point score with a note for each category.

| Category                     | Points |
| ---------------------------- | ------ |
| Scope and deliverables       | 25     |
| Features and functionality   | 20     |
| Deadline and budget          | 20     |
| Content and responsibilities | 15     |
| Target audience              | 10     |
| Hosting and maintenance      | 10     |

80 and above is High readiness, 50 to 79 is Moderate, and below 50 is Low. The score measures how complete a request is, based on our rules. It does not predict project success.

### 2. Request comparison

Paste the original request and the client's follow-up to see what was **added**, **resolved**, **unchanged** and **still missing**, with the change in readiness score. Comparison runs in the browser.

### 3. PDF and DOCX export

Export the full report, brief, checklist or questions.

- **DOCX:** downloads directly. The page generates the file itself using a browser-based ZIP/XML generator.
- **PDF:** downloads from the Flask backend when it is connected and available. Otherwise the browser's print dialog opens; choose **Save as PDF**.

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
- Flask-based AI backend developed and uploaded to the GitHub repository.
- Backend connection through the frontend, with browser-based rule analysis available as a fallback if the backend is unavailable.

## How to use

1. Paste a client message, or choose a sample.
2. Select **Analyse Request**.
3. Review the Readiness Score and the Confirmed, Unclear and Missing items.
4. Edit the brief, checklist and questions.
5. Generate the clarification email, export the documents, or save the project.
6. When the client replies, compare the two versions.
7. Connect the Flask backend through the backend status button in the navigation bar to use the backend-supported analysis and PDF export functionality.

## Run it locally

No frontend installation or build step is needed. Open `index.html` in a modern browser.

To serve it over HTTP instead:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

The Flask backend is maintained separately in the project repository. To use backend functionality locally, configure and run the backend and enter its URL through the frontend's backend status button.

## Technical details

| Part          | Implementation |
| ------------- | -------------- |
| Interface     | HTML5 and CSS3, responsive layout |
| Frontend logic | Plain JavaScript, no frontend frameworks or libraries |
| Frontend analysis fallback | Regular expressions and word lists (English) |
| Backend        | Python and Flask |
| AI analysis    | Flask-based AI backend connected to the frontend |
| DOCX fallback | Small ZIP/XML generator written in JavaScript |
| PDF export     | Backend-supported PDF export with browser print fallback |
| Storage       | `localStorage` for history, theme and backend URL |

**Flow:** input validation → backend/browser analysis → evidence check → readiness score → editable outputs → export.

**Evidence rule:** a confirmed item must quote a phrase that exists in the client's request.

### Optional backend

BriefReady includes a Flask-based AI backend that has been developed and uploaded to the GitHub repository. The frontend can connect to this backend using the backend URL configured through the status button in the navigation bar.

When the backend is connected and available, the frontend can send the project description for backend analysis and use the backend-supported export functionality. If the backend is unreachable, the application falls back to its browser-based rule analysis so that the core workflow remains usable.

| Endpoint                | Purpose |
| ----------------------- | ----------------------------------------- |
| `GET /api/health`       | Checks whether the Flask backend is available |
| `POST /api/analyze`     | Sends the project description for analysis using `{ "projectDescription": "..." }` |
| `POST /api/export-pdf`  | Generates and returns a PDF using `{ "title", "brief" }` |
| `POST /api/export-docx` | Backend DOCX export endpoint using `{ "title", "brief" }` |

The backend is maintained separately from the frontend and is available in the project's GitHub repository. Configure the backend URL in the frontend before using backend-supported features.

**Data handling:** Without a backend connection, request text is processed in the browser using the built-in rules. When the backend is connected, the request text is sent to the Flask backend for processing.

## Testing notes

Run on 12 December 2026 with a script-driven headless Chromium browser, opening the HTML file directly with **no backend**. These results verify the browser-based workflow and fallback functionality; they do not represent backend integration test results.

| Test                                          | Result |
| --------------------------------------------- | --------------------------------------------------------- |
| Vague website sample                          | Pass: 1 confirmed, 4 unclear, 9 missing; score 26         |
| Mobile app sample                             | Pass: 7 confirmed, 3 unclear, 6 missing; score 68         |
| Logo sample                                   | Pass: asks about formats, not pages; score 38             |
| Deadline and budget detection                 | Pass: full phrases captured                               |
| Empty and very short input                    | Pass: rejected with a message                             |
| Meaningless text                              | Pass: nothing confirmed; score 0                          |
| Sample comparison                             | Pass: score 26 → 81                                       |
| Add and delete checklist items and questions  | Pass                                                      |
| Copy brief, checklist, questions, full report | Pass                                                      |
| DOCX download (browser fallback)              | Pass: file opens with a DOCX library                      |
| PDF fallback                                  | Pass: print dialog is requested (saved PDF not inspected) |
| Email generation                              | Pass                                                      |
| Save, reload and reopen a project             | Pass                                                      |
| 360 px and 768 px widths                      | Pass: no horizontal scrolling                             |

## Known limitations

- **Repeated mentions can be over-flagged.** In "I need a website with login. The login must use email.", the second sentence is marked too vague.
- Browser fallback rules match words and patterns, not meaning.
- English only.
- History stays in one browser and is not synced.
- Backend-supported features depend on the Flask server being available and correctly configured.

## Changes from the original plan

| Original plan                             | What we built                                      | Why                                                             |
| ----------------------------------------- | -------------------------------------------------- | --------------------------------------------------------------- |
| Flask and NLP/AI analysis (Round 1)       | Flask-based AI backend with browser rule fallback | Provides backend-supported analysis while keeping the core workflow usable without a server |
| Five-section brief (Round 2)              | Ten-section brief                                  | Covers timeline, budget, responsibilities and pending decisions |
| PDF and DOCX export (deferred in Round 2) | Added, with browser and backend-supported functionality | Makes briefs easy to share |

## Team contributions

| Member                 | Role                              | Round 3 contributions |
| ---------------------- | --------------------------------- | --------------------- |
| Deepansh (Team Leader) | Frontend and requirement analysis | Frontend development, requirement analysis and integration of the backend with the application |
| Dharna                 | Backend and testing               | Flask AI backend development and testing |
