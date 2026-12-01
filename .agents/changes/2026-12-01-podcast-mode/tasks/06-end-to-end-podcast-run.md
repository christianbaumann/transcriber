---
id: 06
dependencies:
- 02
- 03
- 04
- 05
---

# Task 06: End-to-end podcast run and talk regression

The changed skill turns the Bolton episode into an article without prompt-level overrides and passes the new eval; one talk reference still passes its eval.

## Intended outcome

- A plain `/transcribing-talks <url or video>` run on the Bolton episode skips slicing, writes `speakers.md`, sets `PODCAST`, and produces an article that passes coverage and attribution thresholds
- `extreme-learning-eclipsecon` run passes its existing eval (slicing, slide recall, unspoken coverage unchanged)
- Results recorded in `evals/README.md`

## References

* `design.md#podcast-mode-after-the-first-run`
* `tasks/02` to `tasks/05`
* Touches: run output under `out/` (gitignored), `.claude/skills/transcribing-talks/evals/README.md` (results), `backlog.md` (defects found)

## Work

* [ ] Run the skill on the Bolton episode with no extra instructions; new run name per step 0
* [ ] Grade with `grade.py`; compare with task 01 article
* [ ] Run the skill on `extreme-learning-eclipsecon`; grade
* [ ] Record both results in `evals/README.md`; defects into `backlog.md`

## Verification

* [ ] Bolton run: no `slices/`, `speakers.md` present, article passes the new thresholds
* [ ] Talk run: passes `evals.json` thresholds as before
* [ ] No orchestrator intervention beyond the two user gates was needed (manual testing required: run is interactive)
