---
id: 05
dependencies: []
---

# Task 05: Eval for recordings without a deck

The Bolton episode becomes a reference recording, and `grade.py` grades topic coverage and attribution for recordings without a deck, so podcast runs are measured like talk runs.

## Intended outcome

- `testdata/talks/software-testing-unleashed-bolton/` holds `talk.json` and a hand-checked `topics.md` (YouTube chapters plus key claims, each with its speaker); the video is gitignored and restorable
- `grade.py` on a truth dir without `slides/`: skips slide recall and unspoken coverage, reports topic coverage (share of `topics.md` claims found in the article) and attribution (claims credited to the right person, none to the wrong one)
- `evals.json` has an entry for it with thresholds; talk evals unchanged

## References

* `design.md#podcast-eval`
* `notes.md` (what failed in task 01: attribution, dropped boundary points)
* Touches: `testdata/talks/software-testing-unleashed-bolton/`, `.claude/skills/transcribing-talks/evals/grade.py`, `.claude/skills/transcribing-talks/evals/evals.json`, `.claude/skills/transcribing-talks/scripts/tests/test_grade.py`, `.claude/skills/transcribing-talks/evals/README.md`, `.gitignore`, `scripts/restore-testdata.sh`
* Source for `topics.md`: `out/simple-output-checks-are-hopeless-against-language-models-lehziklyxv4/article/transcript.md`, YouTube chapters in `out/youtube/*LehZiklyxV4*.info.json`

## Work

* [ ] `talk.json` (title, speaker with roles, event, date, duration, no slide fields) and draft `topics.md` from transcript and YouTube chapters; user checks `topics.md`
* [ ] `.gitignore`: the video under its actual extension (`video.mkv`); `restore-testdata.sh`: restore it (yt-dlp download or copy, matching the script's approach)
* [ ] `grade.py`: no-deck path, topic coverage and attribution metrics with named constants; thresholds in `evals.json`
* [ ] `test_grade.py`: fixtures for the no-deck path (claim found, missing, misattributed); `evals.json` expectations stay equal to `grade.expectation_texts`
* [ ] `evals/README.md` and `CLAUDE.md` (Evals, Reference talks): new metrics and recording

## Verification

* [ ] `grade.py` on task 01's article gives a coverage and attribution result; a hand-made misattribution in a copy of the article lowers the attribution score
* [ ] `grade.py` on a talk reference gives the same result as before
* [ ] Script tests pass
* [ ] `topics.md` confirmed by the user (manual testing required)
