---
id: 02
dependencies: []
---

# Task 02: Orchestrator decides slicing and podcast mode

`transcribing-talks` handles a recording without slides and with several people: a contact sheet decides whether to slice, a speaker-turn pass writes `SPEAKERS`, and the orchestrator sets `PODCAST` and hands the new inputs to the briefs.

## Intended outcome

- Recording with no screen content: steps 3 and 5 are skipped, no `slices/` or slide notes, one still frame as `HEADER_IMAGE`; the review page runs for the info area only
- Recording with slides: slicing as before (no regression for the reference talks)
- Every run has `$WORK/speakers.md`; `PODCAST` is true when the user says "podcast" or `speakers.md` lists 2 or more people with substantive turns
- `$WORK/yt-chapters.txt` exists when `YT_INFO.chapters` has entries
- Info area follows the podcast source order: spoken intro, `YT_INFO.description`, video text; the channel counts as the host's name only when nothing else names the host, and is marked for review

## References

* `design.md#podcast-mode-after-the-first-run` (flow, interfaces table)
* `design.md#speaker-turn-pass-before-the-outline`, `#detection-contact-sheet-for-slicing-voices-for-podcast-mode`, `#info-sources-for-podcasts`
* `notes.md` (task 01 findings)
* Touches: `.claude/skills/transcribing-talks/SKILL.md`, new `.claude/skills/transcribing-talks/references/speaker-turns.md`, `README.md`, `CLAUDE.md`
* Format precedent: `out/agiletd-futurelab-pruggern-2026-agiletd-2026/work/speakers.md`

## Work

* [ ] `SKILL.md` step 0: contact sheet command (one frame every 90 s, `tile=5x4`, into `$WORK`), orchestrator reads it and decides slicing; `PODCAST` from the user's words
* [ ] `SKILL.md` steps 3, 5, 10, 12: skip paths without slices (no `pipeline.py slide-excerpts`, no `pipeline.py reference`, no log merge); `HEADER_IMAGE` extraction with `ffmpeg`
* [ ] New step after step 4: one subagent with `references/speaker-turns.md` writes `SPEAKERS`; orchestrator sets `PODCAST`
* [ ] `references/speaker-turns.md`: brief with the `SPEAKERS` format from the design (people with role and name source, turns with confidence, Whisper misspellings) and a done check
* [ ] `SKILL.md` steps 7 to 9: pass `SPEAKERS`, `YT_CHAPTERS`, `PODCAST`, `HEADER_IMAGE` to the briefs (names as in the design; the briefs' use of them is task 03); step 8 calls `chapter-excerpts --context 1` (option from task 04)
* [ ] `SKILL.md` step 6: podcast source order and channel-as-host rule
* [ ] `README.md`: podcasts and recordings without slides as input, what changes in the output; `CLAUDE.md`: new brief, new `WORK` files, status line

## Verification

* [ ] Dry read of `SKILL.md` for the Bolton episode: every step says what to do without slices, and no step requires a file that is not produced
* [ ] Dry read for a reference talk (`extreme-learning-eclipsecon`): steps unchanged apart from the speaker-turn step and the contact sheet
* [ ] `speaker-turns.md` run by hand on the Bolton transcript (`out/simple-output-checks-are-hopeless-against-language-models-lehziklyxv4/article/transcript.md`) gives a `speakers.md` with Bolton and Seidl, and attributes the turns that task 01 mixed up (notes.md) correctly
* [ ] `README.md` and `CLAUDE.md` describe the new behavior without duplicating each other
