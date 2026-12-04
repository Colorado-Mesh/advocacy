# Newsletter Lifecycle

How an issue of *Colorado Mesh Monthly* goes from raw chatter to a published issue.

There are two tracks that run in lockstep:
- **Code lifecycle** — the automated pipeline (like CI stages) that produces artifacts.
- **Editorial lifecycle** — the human review gates between stages. Nothing advances
  past a gate without a human's OK.

The whole point: **automation drafts, humans decide.** Every stage has an artifact
you can look at, and every gate is a real chance to change course cheaply — it's
much easier to cut a topic from a list than to rewrite a laid-out PDF.

```
  STAGE                 ARTIFACT                     GATE (who signs off)
  ─────────────────────────────────────────────────────────────────────────
  0. Gather        →    raw messages (LOCAL ONLY)    — (automated, private)
  1. Topics list   →    PICK-LIST.md                 ▸ GATE 1: admins pick topics
  2. Markdown draft→    draft.md                      ▸ GATE 2: editors edit copy
  3. Text export   →    newsletter-<month>.txt        ▸ GATE 3: final read-through
  4. Publish       →    draft.md + .txt (+ PDF)       ▸ GATE 4: admin approval → ship
```

---

## Stage 0 — Gather  *(automated · private)*
Pull the month's activity. **This is the only stage whose raw output never leaves
the local machine.**
- **Code:** `tools/gather-wiki.py` (wiki, read-only) + `tools/gather-discord.py`
  (Discord, token pasted per-run, never stored). Then `tools/triage-stage1.py`
  (mechanical scoring) → `tools/triage-stage2.py` (LLM clustering via homelab vLLM).
- **Artifact:** `issues/<month>/data/` — raw messages, shortlist, candidates.
  **Git-ignored. Never committed** (see DATA-PRIVACY.md).
- **No gate** — this is plumbing. It feeds Stage 1.

## Stage 1 — Topics List  ▸ **GATE 1: Admins pick the topics**
Turn candidates into a decision-ready list and hand it to the admins FIRST.
- **Code:** `tools/make-pick-list.py` → `issues/<month>/PICK-LIST.md`.
- **Artifact:** `PICK-LIST.md` — every candidate as a checkbox, by section.
- **Gate:** admins tick what belongs in the issue, cut the rest, add anything
  missed, and fix mis-categorization. **Cheapest place to steer the issue.**
  Output: the approved topic set.

## Stage 2 — Markdown Draft  ▸ **GATE 2: Editors edit the copy**
Compose the picked topics into real prose, in the newsletter voice.
- **Code:** composed against `docs/voice-guide.md` + `templates/draft-template.md`,
  reading `issues/<month>/carryover.md` for multi-month threads. Multi-sentence
  detail; `[CONFIRM]` on anything unverified.
- **Artifact:** `issues/<month>/draft.md` — plain markdown, easy for anyone to edit.
- **Gate:** editors rewrite freely, fix tone, resolve every `[CONFIRM]`, and run:
  - `tools/dedup-check.py draft.md` — flags repeated facts across sections.
  - the fact-check checklist in `docs/EDITORIAL.md` (callsigns, attributions, numbers).
  No `[CONFIRM]` markers may remain. Output: approved copy.

## Stage 3 — Text Export  ▸ **GATE 3: Final read-through**
Export the approved markdown to plain text and give it one last read.
- **Code:** `tools/md-to-text.py draft.md` → `issues/<month>/newsletter-<month>.txt`.
- **Other formats:** `tools/export-formats.py draft.md` builds a standalone HTML page, an
  EPUB, Discord-ready messages, and a blog post from the same markdown.
- **Optional PDF:** `tools/build-pdf.py draft.md` → styled HTML
  (`templates/pdf-template.html` + `brand/`) → Browserless → PDF. Make one only if
  someone wants a printable copy. If you do, choose the Photo of the Month here
  and proof every page.
- **Gate:** read the text version top to bottom: links, names, no leftover
  `[CONFIRM]` markers. Fixes loop back to Stage 2 (cheap).

## Stage 4 — Publish  ▸ **GATE 4: Admin approval → ship**
Release the issue.
- **Code:** re-run `tools/md-to-text.py` on the final draft (and `tools/build-pdf.py`
  if a PDF is wanted).
- **Gate:** an admin gives the final yes.
- **Ship:**
  1. Commit the issue's markdown + text export (and PDF if made) to the advocacy
     repo (NOT the data/).
  2. Post to Discord (link to the markdown, or paste the text version) in the
     agreed channel; pin it.
  3. Update `carryover.md`.

---

## Feedback loops (where things go backward)
- Gate 1 → back to Stage 1: admins want different topics. Re-issue the pick list.
- Gate 2 → stays in Stage 2: editors rewrite copy directly in the markdown.
- Gate 3 → back to Stage 2: layout looks fine but copy needs a tweak → edit md,
  re-render. Layout-only issues are template changes (rare, affect all issues).
- Gate 4 → back to Stage 3/2: any last "actually, change X" before shipping.

## Cadence
- **Monthly.** Each issue covers the prior month. (The first issue, Aug+Sept 2026,
  is a catch-up covering two months — see that issue's notes.)
- Stage 0 is incremental: the Discord gatherer keeps a high-water mark so each
  month only pulls what's new.

## Git workflow (one branch per issue)
- `main` holds **published** issues and the tooling.
- Each month's issue is built on its own **feature branch**: `issue-YYYY-MM`
  (e.g. `issue-2026-10`). All the drafting, feedback, and PDF iteration happen
  there — `main` stays clean.
- When the issue ships (Gate 4 approved), open a PR from `issue-YYYY-MM` into
  `main` and merge it. Delete the branch after merge.
- Only the publishable artifacts are committed (draft.md, the text export, and a PDF if one was made); raw data,
  photos, and state stay gitignored (see DATA-PRIVACY.md).

## Who does what
| Role | Stages | Notes |
|---|---|---|
| Kiro (tooling) | 0, and drafts 1–4 | Gathers, triages, composes, renders. Never publishes. |
| Admins | Gate 1, Gate 4 | Pick topics; give final approval. |
| Editors | Gate 2, Gate 3 | Edit copy, resolve CONFIRMs, proof the PDF. |
| Fact-checker (admin) | Gate 2 | Verify callsigns, attributions, numbers. |

See `docs/EDITORIAL.md` for the fact-check standard and `DATA-PRIVACY.md` for what
does and doesn't get committed.
