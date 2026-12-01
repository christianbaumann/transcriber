# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Status

Design and tasks exist under `.agents/changes/2026-11-26-talk-to-article/` and `.agents/changes/2026-11-26-backlog-qa-dragons/`; all tasks done. `.agents/changes/2026-11-27-key-slides/` (slide images in the article, multi-layout slicing): tasks 03 to 05 done, 01, 02, 06 open. `.agents/changes/2026-11-27-output-under-out/` (all run output under `out/<name>/`): all tasks done; a full pipeline run in the new layout is still open. `.agents/changes/2026-12-01-podcast-mode/` (podcasts as input): task 01 done (one-off run with prompt-only adjustments, findings in `notes.md`); podcast mode designed, tasks 02 to 06 open. Open skill defects are in `backlog.md`. The orchestrator `transcribing-talks/SKILL.md` runs the full pipeline; `transcribing-talks/evals/` grades runs against the reference talks.

## Dependencies on sibling projects

- **Slicing:** https://github.com/christianbaumann/video-slicer (skill `video-slicer`). Default output `<video>-slices/NNNN_HH-MM-SS.png`, the orchestrator passes `out/<name>/slices/` via `export.py --output`; the timestamp is when the slide appears, which is what aligns images with the transcript.
- **YouTube download:** same approach as `/Users/christian.baumann/git_repos/_own/music-transcriber/.claude/skills/downloading-youtube-video/SKILL.md`. Core command (from repo root, URL single-quoted):
  ```bash
  uvx 'yt-dlp[default]@latest' --no-playlist -S res --merge-output-format mp4/mkv \
    --restrict-filenames -P out/youtube --print after_move:filepath '<url>'
  ```
  URL must name exactly one video; retry once on network error; stop on DRM.
- Precedent in music-transcriber: both skills are vendored into `.claude/skills/` (video-slicer with a provenance comment naming the source commit) and run as one subagent each, the orchestrator briefing them with absolute paths (`music-transcriber/.claude/skills/transcribing-sheet-music/references/youtube-input.md`). Like music-transcriber, the slicer brief overrides the slicer's step 5 (review): each candidate gets the transcript excerpt of its time range, demo frames (IDE, terminal, browser) are kept when the speaker refers to them, otherwise the slicer's own rules apply (drop repeats, earlier build steps). The override must track changes to the slicer's step 5.

## Packaging as a skill

- A skill is a directory with a `SKILL.md` (YAML frontmatter: `name`, `description`; body: instructions) plus optional `scripts/` and `references/`
- Deterministic, mechanical steps (audio extraction, transcription) belong in scripts; judgment steps (chapter boundaries, prose rewriting, choosing which images matter) stay in `SKILL.md` instructions for the model

## Skills

- `.claude/skills/downloading-youtube-video/`: vendored from music-transcriber (commit named in the provenance comment); only change is `--write-info-json`, so the download yields `out/youtube/<Title>-[<id>].info.json` (`title`, `uploader`, `upload_date`, `webpage_url`, `duration`, `description`) next to the video

- `.claude/skills/transcribing-talks/`: orchestrator. `SKILL.md` has steps 0 to 12 with done criteria; `references/slicer-review.md` overrides the slicer's step 5; `references/slide-processing.md` and `references/article-writing.md` are the subagent briefs

## Decisions

User-visible behavior (output layout and formats, article language, info area, review pass, when screenshots are shown) is in [README.md](README.md). Implementation details:

- **video-slicer:** vendored into `.claude/skills/video-slicer/` with a provenance comment naming the source commit; runs as a subagent
- **YouTube download:** vendored copy of music-transcriber's `downloading-youtube-video` skill; runs as a subagent; needs `--write-info-json` added for the info area
- **Transcription:** `mlx_whisper` with model large-v3, word-level timestamps (used to align slides with text)
- **HTML:** built with `pandoc`, KaTeX for formulas; `build_html.py` uses `--embed-resources --math-method=katex`, which fetches KaTeX (JS, CSS, fonts) from pandoc's default CDN at build time and inlines it (~1.7 MB), so the build needs network but the output renders offline; reads `markdown+gfm_auto_identifiers` so heading ids are GitHub-style (`#43-too-many-arguments`, matching article.md links) and fails on any internal link without a matching id
- **Diagrams:** `.drawio` kept next to its exported SVG; decide per diagram whether another format (e.g. Mermaid) works better
- **Formulas:** LaTeX (`$…$`/`$$…$$`) in the slide note and the article (KaTeX); the rendered image is only for the review page, `review.py` shows it, the article does not embed it
- **Slide reading:** Claude reads each slide image; `tesseract` OCR as cross-check for small text
- **Per-slide brief:** `.claude/skills/transcribing-talks/references/slide-processing.md`; the orchestrator passes `SLIDE`, `EXCERPT`, `OUT` (article folder), `NOTES` as absolute paths; one subagent per slide writes `$NOTES/NNNN.md`
- **Article briefs:** `.claude/skills/transcribing-talks/references/article-writing.md` holds the outline, chapter and edit briefs; the orchestrator passes `TRANSCRIPT`, `NOTES`, `OUT`, `WORK`, `LANGUAGE` (plus `OUTLINE`, `EXCERPT`, `CHAPTER_FILE`, `INFO`, `ARTICLE` per brief) as absolute paths. `transcript.py --excerpt` has no slide markers, so chapter writers also read the range in `transcript.md`.
- **Image editing:** article uses the edited images; originals stay in `out/<name>/slices/`; every ImageMagick command is logged
- **Review pass:** after approval, the original screenshots of re-created items stay in a reference folder
- **Speaker inset:** the slicer agent crops a webcam overlay out when it can, else reports it as `overlay` (`WxH+X+Y` in slice pixels); the orchestrator passes it as `OVERLAY` to the slide agents, which fill it with the background in edited images when it covers no slide content
- **Concurrency:** `MAX_PARALLEL = 6` subagents at once (per-slide, per-chapter); fixes after the review run one after another because they edit `article.md`
- **One `info.json`:** the orchestrator writes `$WORK/info.json` (keys as `review.py` expects) before the outline; it is the edit brief's `INFO` and the review page's `--info`. `answers.json` info values go back into `info.json` and the article's info area; `fix` items are redone by one subagent per slide, which also edits the article (the brief names the changed text so prose that quotes it is updated too)
- **Slide images:** every slide note has `edited_image`, also `text` slides; `show_screenshot` only feeds the writers' rules. The outline names `title_slide: N` (front matter) and `Divider: N` (line after a `##` heading); a chapter with a divider starts at the paragraph holding its marker. Writers place the divider below `##`, the edit pass the title slide below the info area. Design: `.agents/changes/2026-11-27-key-slides/design.md`
- **Review order:** per design the review page comes after the edit pass, so answers are applied to a finished `article.md`
- **Info area / title:** fallback order for the title is title slide or speaker's introduction, then file or video name

## Commands

- Slicer tests (needs `ffmpeg`, `ffprobe`; ~30 s), from the repo root:
  ```bash
  uv run --with pytest pytest -o pythonpath=.claude/skills/video-slicer/scripts .claude/skills/video-slicer/tests
  ```
  The tests live under the vendored skill (not a root `tests/`) so they do not clash with later skill tests; the `-o pythonpath` replaces the source repo's `pyproject.toml` setting. Two path constants in `test_detect.py` and `test_score_pipeline.py` differ from upstream for that layout.
- HTML build (needs `pandoc` and network for KaTeX, also for its tests; tests skip without pandoc; reads `markdown+gfm_auto_identifiers` and fails on internal links without a matching id), from the repo root:
  ```bash
  .claude/skills/transcribing-talks/scripts/build_html.py article.md --out article.html
  uv run --with pytest pytest .claude/skills/transcribing-talks/scripts/tests/test_build_html.py
  ```

Scripts live in `.claude/skills/transcribing-talks/scripts/` (PEP 723, run with `uv`):

```bash
# tests (no model needed)
uv run --with pytest --with pyyaml --with numpy --with pillow --with scipy pytest .claude/skills/transcribing-talks/scripts/tests
# transcription: writes <dir>/whisper.json, prints language
.claude/skills/transcribing-talks/scripts/transcribe.py <video> --out <dir> [--language de] [--initial-prompt '<terms>']
# transcript with slide markers / excerpt of a range
.claude/skills/transcribing-talks/scripts/transcript.py <dir>/whisper.json --slices <video>-slices --out <dir>/transcript.md
.claude/skills/transcribing-talks/scripts/transcript.py <dir>/whisper.json --excerpt 00:12:00-00:13:30
```

- `transcribe.py` uses `mlx_whisper` from PATH, else `uvx --from mlx-whisper`; model `mlx-community/whisper-large-v3-mlx`
- `mlx_whisper` exits 0 when the model download fails (e.g. `~/.cache/huggingface/hub` symlink to an unmounted drive); set `HF_HUB_CACHE` to override
- `transcribe.py` passes `--condition-on-previous-text False`: with it on, whisper repeated sentences in loops on a 22 min talk; `--initial-prompt` keeps names and terms consistent
- Excerpt range is `[start, end)` on word start times
- `pipeline.py` (needs `pyyaml`): `slide-excerpts <whisper.json> <slices> --out <dir>`, `chapter-excerpts <whisper.json> <outline.md> --out <dir> [--context N]` (N paragraphs as `[context before]`/`[context after]` lines around `[chapter]`), `reference <notes> <article>` (copies the originals of slides with review items to `<article>/reference/`)
- `review.py --notes <slides dir> --info <info.json> --out <dir> [--article <dir>] [--timeout S] [--no-open]`: serves the review page on a free localhost port, writes `<dir>/answers.json` on submit and exits 0; exits 1 on timeout, no file. Prints `Review page: <url>`; the orchestrator opens it for the user and waits for exit, then reads `answers.json` (`{"info": {...}, "items": {"<slide>/<item>": {"status": "ok"|"fix", "comment": ""}}}`)
  - `info.json`: object with keys `title`, `event`, `date`, `source`, `duration`, `speaker`; missing, null or empty = gap, shown highlighted
  - Items (keys `<slide>/...`): each `assets` image except `.drawio` (key `<slide>/<asset>`), plus from the note body, as the per-slide brief writes them, each fenced code block, Markdown table and `$$…$$` formula (`code-N`, `table-N`, `formula-N`). Formulas are typeset by KaTeX from a CDN (offline: LaTeX source) and shown with the slide's asset images; such slides get no separate asset items
  - Relative `assets` and `image` paths resolve against `--article` (default: parent of `--notes`)

## Evals

- `.claude/skills/transcribing-talks/evals/`: `evals.json` (thresholds and required files in one place, one entry per reference talk), `trigger_evals.json`, `grade.py <article dir> <ground truth dir> [--slices DIR] [--out grading.json]`, README with results. The test in `test_grade.py` keeps `evals.json` expectations equal to `grade.expectation_texts`
- Metrics, constants and results: [evals README](.claude/skills/transcribing-talks/evals/README.md). `talk.json` may carry `not_shown` (`{slides, reason}`) for deck slides the recording never shows

## Reference talks

- `testdata/talks/<name>/` holds the reference talks:
  - `fool-with-a-tool`: askui, 55 slides
  - `extreme-learning-eclipsecon`: 31 slides
  - `dragons-agiletd`: AgileTD 2025, 33 slides, two speakers in one `speaker` string; the pptx has 41 slides and the PDF 33, ground truth follows the PDF numbering, mapping in `talk.json`
  - Design: `.agents/changes/2026-11-26-talk-to-article/design.md#reference-talks-for-evals` (first two), `.agents/changes/2026-11-26-backlog-qa-dragons/design.md` (Dragons)
- Gitignored: `video.mp4`, `deck.pptx`, `deck.pdf`. Restore on a fresh clone with `scripts/restore-testdata.sh [source-dir]` (copies from `~/Downloads` by original file name)
- Committed ground truth: `slides/NN.png` (100 dpi, 1000x563, PNG8, from the PDF, final state of animated slides), `slides.md` (pptx-to-markdown text and speaker notes, `# Slide N` per slide; image links and alt text dropped, the PNGs carry the images), `talk.json` (title, speaker, event, date, duration, slide count, animated slides, optional `note` with the slide mapping when deck and PDF differ). Date is month precision for askui and year only for EclipseCon and Dragons (not in the decks)
- `slides.md` keeps the social-handle footer of each slide (e.g. `@chrissbaumann #EclipseCon`); unspoken-content checks must ignore it

## Conventions

- Trunk is `main` (no `development` branch in this repo)
