# Findings from the first podcast run

Run: `out/simple-output-checks-are-hopeless-against-language-models-lehziklyxv4/`, 2026-12-01. Result: `article/article.md` (8 chapters plus conclusion, ~2650 words), `article/article.html`. Skill files unchanged; all adjustments in the subagent prompts.

## Per run adjustment

| Adjustment | Worked? | Prompt text needed | Skill change proposed |
|---|---|---|---|
| Skip slicing (steps 3, 5) | yes | none; contact sheet (`ffmpeg fps=1/90,tile=5x4`) decided it | Step 0 or 3: contact sheet first; skip slicer when it shows no screen content |
| Still frame header | yes | edit brief: exact image line in place of the title slide | Edit brief 2.1: "else a header image if the orchestrator names one" |
| YouTube chapters as frame | yes | the chapter list with times, "merge, split, rename by content" | Outline brief: optional `CHAPTERS` input from `YT_INFO.chapters`; also useful for talks |
| Q&A rule off | yes | explicit list of what `Not in article` may hold (teaser, intro, greetings, goodbye) | Outline brief: podcast variant of the rule; cold-open teaser is a new drop reason |
| Content by topic | yes | "host questions are not content; fold the topic into the flow" | Writing rules: podcast paragraph |
| Attribution by name | mostly | "according to Bolton", never "the speaker"; Seidl only with substance | Writing rules: `SPEAKERS` input (names, roles) replaces "the speaker" |
| Info area | partly | none | Step 6: see "Info sources" below |
| Review page, info only | yes | none; `review.py` serves "items (0)" with an empty notes folder | none |

## Problems seen

- **Host vs guest confusion.** No speaker labels; chapter writers gave two Seidl remarks to Bolton and one Bolton remark to Seidl. The edit pass fixed them only because the brief named the suspicious spots. Mode B needs either diarization or a speaker-turn pass (as `speakers.md` in the FutureLab run) before the chapters, even for 2 voices.
- **Chapter boundaries cut through turns.** In a conversation one transcript paragraph often holds the end of one topic and the start of the next (host remark plus guest answer). Chapters 1, 5, 7 ended mid-sentence; the reason for "annoyed by the essay" fell between chapter 7 and 8 and was dropped by both. Fixed in the edit pass with a list of boundaries. Proposal: chapter excerpts overlap by one paragraph on each side, or the outline brief says "never split a speaker turn".
- **Outline promises what the excerpt lacks.** Outline `Covers:` of 1.3 named points from the next paragraph; follows from the same boundary problem.
- **Name corrections without slides.** Writing rules only allow spellings from slide notes. Without slides: "Cloud Code" was corrected to "Claude Code" from model knowledge (kept, flagged). Proposal: allow `YT_INFO.description` and the `--initial-prompt` terms as spelling sources.
- **Edit pass skipped its own checks.** It ran only greps; duplicate and link checks were run by the orchestrator. Not podcast-specific.

## Info sources

- The spoken intro named podcast ("Software Testing Unleashed"), conference (EuroSTAR 2026, Oslo) and guest, but not the host. The backdrop says "EuroSTAR Community Podcast"; the intro won.
- Host name only from the channel (`uploader`). The rules forbid it alone, so `speaker` stayed "Michael Bolton (guest)", confirmed on the review page. The article named "Richard Seidl, the host" (from the prompt); afterwards the user decided to add "Richard Seidl (host)" to `speaker`. Mode B: decide whether the channel counts for the host when the channel is a person's name.
- Recording date not stated; `date` is the upload date.

## Open questions of the design

- Detect a podcast: user says so, or the contact sheet shows people only. YouTube metadata had no reliable marker. Still open.
- Speaker map threshold: needed already for 2 voices (see above). Answered.
- Video text as info source: backdrop was not needed and conflicted with the intro. Rank it below the spoken intro.
- Eval ground truth: still open.
