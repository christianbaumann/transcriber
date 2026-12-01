---
id: 04
dependencies: []
status: done
---

# Task 04: Chapter excerpts with context paragraphs

`pipeline.py chapter-excerpts --context N` gives each chapter writer the N transcript paragraphs before and after its range, so writers see the full turn around a boundary.

## Intended outcome

- With `--context N`, each `NN.txt` has three marked parts: context before, the range's text, context after; paragraphs as `transcript.split_paragraphs` defines them
- First chapter has no context before, last none after
- Without `--context` (or `0`), output is byte-identical to today

## References

* `design.md#chapter-boundaries-at-turn-starts-excerpts-with-context`
* `design.md#podcast-mode-after-the-first-run` (interfaces table)
* Touches: `.claude/skills/transcribing-talks/scripts/pipeline.py`, `.claude/skills/transcribing-talks/scripts/tests/test_pipeline.py`
* Uses: `transcript.load_words`, `transcript.split_paragraphs`, `transcript.excerpt`

## Work

* [x] Add `--context` to the `chapter-excerpts` subcommand; build context from the paragraphs adjacent to the range
  **Note:** A paragraph cut by a range boundary contributes its outside part as extra context, on top of the N full paragraphs (not specified in the design; keeps the whole turn visible)
* [x] Mark the parts with plain-text lines (e.g. `[context before]`, `[chapter]`, `[context after]`); document the markers in the module docstring for task 03 to reference
* [x] Tests: context at both ends, at first and last chapter, a range boundary inside a paragraph, default unchanged
* [x] `CLAUDE.md` Commands: `chapter-excerpts ... [--context N]`

## Verification

* [x] New tests pass; full script test suite passes (`uv run --with pytest --with pyyaml --with numpy --with pillow --with scipy pytest .claude/skills/transcribing-talks/scripts/tests`)
  **Note:** Verified: 69 passed; default output byte-identical to the previous `pipeline.py` on the Bolton run (`diff -r`, 8 files)
* [x] On the Bolton run, `--context 1` excerpt 07 shows the 00:23:56 paragraph (Bjarnason "annoyed" reason) as context after
  **Note:** Verified by running `chapter-excerpts --context 1` on the Bolton `whisper.json` and `work/outline.md`
