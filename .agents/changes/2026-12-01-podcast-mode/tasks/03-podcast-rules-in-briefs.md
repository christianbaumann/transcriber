---
id: 03
dependencies: []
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

* [ ] Shared inputs table: `SPEAKERS`, `YT_CHAPTERS`, `PODCAST`, `HEADER_IMAGE`; how excerpt context is marked (format from task 04, as named in the design)
* [ ] Writing rules: attribution and host rules under `PODCAST`; spelling sources
* [ ] Outline brief: `YT_CHAPTERS` frame, turn-start boundaries, podcast `Not in article` list, Q&A rule scope; no `title_slide`, `Divider:` or `slides N-M` when there are no notes
* [ ] Chapter brief: context paragraphs are for reading only; no-notes path skips slide, image and `unspoken` rules and checks
* [ ] Edit brief: `HEADER_IMAGE` in step 2.1; attribution check against `SPEAKERS` in step 3; no-notes path skips 2.9 and 4a

## Verification

* [ ] Rerun outline, chapters and edit pass on the Bolton run with the new briefs and a hand-written `speakers.md` (from task 02's check, or written by hand): no attribution errors, no chapter ends mid-sentence, no point dropped at a boundary (the Bjarnason "annoyed" reason is present)
* [ ] No "the speaker" in the podcast article; no question-answer form
* [ ] For a talk without `PODCAST`, the briefs read as before (diff limited to new conditional paragraphs)
