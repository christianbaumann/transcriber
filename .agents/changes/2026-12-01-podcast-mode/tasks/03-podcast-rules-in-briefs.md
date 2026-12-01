---
id: 03
dependencies: []
status: done
---

# Task 03: Podcast rules in the article briefs

Outline, chapter and edit briefs produce a topic-ordered article with correct attribution when `PODCAST` is set, using `SPEAKERS`, `YT_CHAPTERS` and `HEADER_IMAGE`; talk behavior stays unchanged.

## Intended outcome

- Writers attribute by name from `SPEAKERS` instead of "the speaker"; host questions fold into the flow; the host is named only with substance; no question-answer form
- Outline uses `YT_CHAPTERS` as frame when present (talks too), sets range boundaries only at turn starts from `SPEAKERS`, and drops teaser, intro, greetings, goodbye, promotion; the Q&A rule applies only to an audience Q&A
- Chapter writers read the context paragraphs of an excerpt but write only their range
- Spelling corrections only from slide notes, `YT_INFO.title`, `YT_INFO.description`, the `--initial-prompt` terms; other corrections reported, not applied
- Edit brief places `HEADER_IMAGE` below the info area when there is no title slide, and checks attribution against `SPEAKERS`

## References

* `design.md#what-podcast-changes-in-the-briefs`, `#chapter-boundaries-at-turn-starts-excerpts-with-context`, `#spelling-sources-without-slides`
* `design.md#podcast-mode-after-the-first-run` (interfaces table: input names)
* `notes.md` ("Prompt text needed" column: the wording that worked in task 01)
* Touches: `.claude/skills/transcribing-talks/references/article-writing.md`

## Work

* [x] Shared inputs table: `SPEAKERS`, `YT_CHAPTERS`, `PODCAST`, `HEADER_IMAGE`; how excerpt context is marked (format from task 04, as named in the design)
  **Note:** Markers `[context before]`, `[chapter]`, `[context after]` match `pipeline.py chapter-excerpts --context N`. `YT_INFO` (yt-dlp `.info.json`) added as optional input for the spelling sources
* [x] Writing rules: attribution and host rules under `PODCAST`; spelling sources
  **Note:** Spelling sources named as `YT_INFO.title`, `YT_INFO.description` and the `--initial-prompt` terms
* [x] Outline brief: `YT_CHAPTERS` frame, turn-start boundaries, podcast `Not in article` list, Q&A rule scope; no `title_slide`, `Divider:` or `slides N-M` when there are no notes
  **Note:** Design deviation: the design puts boundaries only at turn starts, never inside a turn. The Bolton guest's turns run 5 to 8 minutes, so the brief also allows a boundary at a topic change inside one speaker's turn that no sentence or reason crosses; otherwise both topics become subchapters of one chapter. Needs user confirmation; `design.md` not yet updated
* [x] Chapter brief: context paragraphs are for reading only; no-notes path skips slide, image and `unspoken` rules and checks
* [x] Edit brief: `HEADER_IMAGE` in step 2.1; attribution check against `SPEAKERS` in step 3; no-notes path skips 2.9 and 4a

## Verification

* [ ] (manual testing required) Rerun outline, chapters and edit pass on the Bolton run with the new briefs and a hand-written `speakers.md` (from task 02's check, or written by hand): no attribution errors, no chapter ends mid-sentence, no point dropped at a boundary (the Bjarnason "annoyed" reason is present)
  **Note:** Partly verified: hand-made `speakers.md` and 6-chapter outline (outline check ok); chapter 6 written twice from the brief, once from a real `chapter-excerpts --context 1` excerpt: attribution correct, no mid-sentence end, both "annoyed" reasons present. Not run: chapters 1 to 5, edit pass, `YT_CHAPTERS` use in the outline step; covered by task 06
* [-] No "the speaker" in the podcast article; no question-answer form
  **Note:** Holds for the chapter written from the brief (grep); whole article in task 06
* [x] For a talk without `PODCAST`, the briefs read as before (diff limited to new conditional paragraphs)
  **Note:** Verified by diff review: changed lines only gain conditional clauses or optional inputs; no talk rule removed
