# ShiftRelay

**Leave the shift. Not the loose ends.**

ShiftRelay is a mobile-first, bilingual (English / தமிழ்) shift handover assistant for small teams. A teammate can speak or type a free-form note, inspect suggested actions with category, owner, and due window, expand a simple next-shift plan, then explicitly review and confirm before the handover is saved. The saved summary can be copied or shared.

## Live demo

GitHub Pages: https://ytamilboys-code.github.io/shiftrelay/

Public repository: https://github.com/ytamilboys-code/shiftrelay

## Run the demo

Open `index.html` in a modern browser, or serve this folder with any static web server. No dependencies or build step are required. Try the sample note, toggle the plan, switch languages, review the proposed handover, confirm it, then try Copy summary or Share handover.

Speech recognition depends on the browser and device. Typing always works. The demo stores confirmed handovers in that browser's local storage; it has no account, server, or team sync.

## AI and data disclosure

This prototype does **not** call Gemini or claim to use a Gemini model. The action suggestions are produced by small, deterministic, readable keyword rules in `app.js`, and the interface labels the experience as a local demo. The local Gemini configuration checked while preparing this project contained no credential/configuration files, and no Gemini API key was found in the process environment. No handover text is sent to a server by this project. A production version could replace `infer()` with a Gemini-backed extraction step, return structured actions with uncertainty and source text, and preserve the review-before-save boundary. That connection is not implemented here.

## Product brief

Small teams often hand over work in a quick conversation or chat. Important follow-ups can be lost between shifts, especially when a note mixes customer promises, stock issues, and equipment checks. ShiftRelay turns one natural-language note into a short, editable, inspectable list. The incoming teammate can see what was inferred, who might own it, and when it matters. The outgoing teammate reviews the complete summary and explicitly confirms it before it is stored locally.

**Audience:** small retail, food service, clinic front-desk, and operations teams with a daily shift change.

**Product principle:** AI may suggest; people assign, correct, and confirm. Suggestions should remain traceable and editable.

**Prototype scope:** responsive one-page web app; English/Tamil UI toggle; optional browser speech recognition; deterministic local extraction; category/owner/due chips; expandable next-shift plan; confirmation modal; local save and copy/share summary.

**Not implemented:** Gemini/API integration, server-side storage, accounts, multi-user collaboration, verified speech transcription in every browser, production-grade Tamil action extraction, notifications, and audit/security controls.

## Build journey

1. Reframed the workflow around a shift boundary: capture a note, inspect the carry-over, plan the next handoff, confirm, share.
2. Chose one concrete front-desk scenario with a supplier promise and a fridge issue to make the extracted details legible in a short demo.
3. Built a responsive single-page prototype with bilingual interface copy and accessible, keyboard-operable controls.
4. Kept model behavior honest: deterministic local rules are disclosed in the product, and a future Gemini integration is described as future work.
5. Added explicit review and confirmation before local persistence, plus a tidy export path for a team chat.

## Submission package

- `index.html`, `styles.css`, `app.js` — runnable prototype
- `ShiftRelay_Deck.pdf` — concise 5-slide project deck (under 5 MB)
- `DEMO_SCRIPT.md` — short walkthrough and truthful narration
- `SUBMISSION_CHECKLIST.md` — readiness and external gates

See `SUBMISSION_CHECKLIST.md` before using this as a submission. The existing hackathon entry in the user's account is associated with another project and should not be edited or replaced as part of this work.
