---
id: 01
dependencies: []
---

# Task 01: Run the first podcast through the pipeline

The Bolton/Seidl episode becomes a topic-ordered article (`article.md`, `article.html`) with the guest's points attributed by name. `notes.md` records what worked and what failed, as input for the podcast-mode design.

## Intended outcome

- Article reads like the talk articles: chapters by topic, no question-answer sequence, host questions dissolved into the text, claims attributed to Bolton (host by name only where he adds substance)
- Info area confirmed by the user on the review page (no review items)
- No slices, slide notes or image log for this run; one still frame below the info area
- Skill files unchanged: all adjustments live in the subagent briefs of this run
- `notes.md` lists, per run adjustment of the design, whether it worked, what the brief had to say, and what the skill would need to change

## References

* `design.md#run-adjustments-first-case`
* `design.md#key-decisions`
* `.claude/skills/transcribing-talks/SKILL.md` (steps 4, 6 to 12; steps 3 and 5 skipped)
* `.claude/skills/transcribing-talks/references/article-writing.md` (outline, chapter, edit briefs; adjusted in the prompts only)
* Video and metadata: `out/youtube/Simple_Output_Checks_Are_Hopeless_Against_Language_Models-[LehZiklyxV4].{mkv,info.json}`
* Run folder: `out/simple-output-checks-are-hopeless-against-language-models-lehziklyxv4/` (`article/whisper.json` exists, language English)
* Writes: run folder, `.agents/changes/2026-12-01-podcast-mode/notes.md`

## Work

* [x] Step 4 without slices: `transcript.py whisper.json --out transcript.md`; no slide excerpts
* [x] Extract one still frame (`ffmpeg`) to `article/images/` for the header
* [x] Step 6: `work/info.json`; `speaker` and `event` per design (intro must confirm both names; backdrop text as event source)
* [x] Step 7: outline brief plus prompt additions: no slides or notes; start from the 8 YouTube chapters (description of the `.info.json`), merge or split to fit, rename by content; Q&A rule off, `Not in article` only greeting, intro, outro, promotion; no `title_slide`
* [x] Step 8: chapter brief plus prompt additions: no notes; attribution by name instead of "the speaker"; host questions not shown as questions
* [x] Step 9: edit brief plus prompt additions: still frame below the info area in place of the title slide; same attribution rule
* [x] Step 10: `review.py` with an empty `work/slides/` (info area only); step 11 info part
* [x] Step 12: `build_html.py`; skip `pipeline.py reference` (no notes)
* [x] Write `notes.md`: per adjustment worked or failed, prompt text that was needed, skill change proposed, open questions of the design answered or still open

## Verification

* [x] `article.md` has the info area, the still frame, `##` chapters by topic, a conclusion **Note:** Verified by reading `article.md`: info bullets, `images/episode.jpg`, chapters 1 to 8, `## 9. Conclusion`
* [x] No question-answer structure: no heading or paragraph that is a host question followed by an answer **Note:** Verified by reading `article.md` and `grep '?$'` (no hits); host questions folded into prose
* [x] Every claim with a source is attributed to Bolton or Seidl by name; no "the speaker" **Note:** `grep -i 'the speaker\|the guest'` finds nothing; attribution mix-ups between host and guest fixed in the edit pass (see `notes.md`)
* [x] Every YouTube chapter's topic is covered in some chapter, or listed in `Not in article` with a reason **Note:** Verified via the outline agent's YouTube chapter mapping; "Output checks don't stand a chance" maps to ch 4, its teaser part is under `Not in article`
* [x] `info.json` equals the confirmed `answers.json` info, and the info area matches it **Note:** Verified by diffing `answers.json` info against `info.json` (identical) and the info area
* [x] `article.html` exists and renders offline; every image path in `article.md` exists below `article/` **Note:** `build_html.py` succeeded; no external `src`/`href` except the YouTube link; `images/episode.jpg` exists
* [x] `grep -nE 'reference/|slices/|/Users/' article.md` finds nothing **Note:** grep printed nothing
* [x] `git diff --stat .claude/` is empty (skill unchanged) **Note:** `git diff --stat .claude/` empty
* [x] `notes.md` covers every row of the design's run-adjustment table **Note:** `notes.md` table has one row per adjustment
