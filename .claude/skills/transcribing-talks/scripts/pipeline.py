#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Mechanical inputs for the orchestrator's subagent briefs.

pipeline.py slide-excerpts <whisper.json> <slices dir> --out <dir>
    writes <dir>/NNNN.txt: the transcript from a slide's appearance to the next slide's
pipeline.py chapter-excerpts <whisper.json> <outline.md> --out <dir> [--context N]
    writes <dir>/NN.txt: the transcript of each chapter's time range in the outline.
    With --context N (N > 0) the file has marker lines on their own line, each followed by its text:
        [context before]  the N paragraphs before the range (plus the part of a paragraph cut by the
                          range start); omitted for a range at the transcript start
        [chapter]         the range's text
        [context after]   the N paragraphs after the range (plus the part of a paragraph cut by the
                          range end); omitted for a range at the transcript end
    Paragraphs are transcript.split_paragraphs; those within a context part are separated by a blank line.
pipeline.py reference <notes dir> <article dir>
    copies the original slide image of every slide with a review item to <article dir>/reference/
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

import review
import transcript

OPEN_END = "end"
CHAPTER_HEADING = re.compile(r"^## (\d+)\. .*?\[(\d\d:\d\d:\d\d)-(\d\d:\d\d:\d\d|end)\]", re.M)
REFERENCE_DIR = "reference"


def slide_excerpts(whisper_json: Path, slices_dir: Path, out: Path) -> list[Path]:
    words = transcript.load_words(whisper_json)
    slides = transcript.load_slides(slices_dir)
    out.mkdir(parents=True, exist_ok=True)
    ends = [s.time for s in slides[1:]] + [float("inf")]
    written = []
    for slide, end in zip(slides, ends):
        path = out / f"{slide.number}.txt"
        path.write_text(transcript.excerpt(words, slide.time, end) + "\n", encoding="utf-8")
        written.append(path)
    return written


def _paragraph_text(words: list[transcript.Word], indices: list[int]) -> str:
    return transcript.join([words[i] for i in indices])


def excerpt_with_context(words: list[transcript.Word], start: int, end: float, context: int) -> str:
    inside = [i for i, w in enumerate(words) if start <= w.start < end]
    chapter = transcript.join([words[i] for i in inside])
    if not inside or context <= 0:
        return chapter
    paragraphs = transcript.split_paragraphs(words)
    first = next(n for n, p in enumerate(paragraphs) if inside[0] in p)
    last = next(n for n, p in enumerate(paragraphs) if inside[-1] in p)
    before = [paragraphs[n] for n in range(max(0, first - context), first)]
    after = [paragraphs[n] for n in range(last + 1, min(len(paragraphs), last + 1 + context))]
    head = [i for i in paragraphs[first] if i < inside[0]]
    tail = [i for i in paragraphs[last] if i > inside[-1]]
    before_parts = before + ([head] if head else [])
    after_parts = ([tail] if tail else []) + after
    sections = []
    if before_parts:
        sections.append("[context before]\n" + "\n\n".join(_paragraph_text(words, p) for p in before_parts))
    sections.append("[chapter]\n" + chapter)
    if after_parts:
        sections.append("[context after]\n" + "\n\n".join(_paragraph_text(words, p) for p in after_parts))
    return "\n\n".join(sections)


def chapter_excerpts(whisper_json: Path, outline: Path, out: Path, context: int = 0) -> list[Path]:
    words = transcript.load_words(whisper_json)
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for number, start, end in CHAPTER_HEADING.findall(outline.read_text(encoding="utf-8")):
        stop = float("inf") if end == OPEN_END else transcript.parse_time(end)
        path = out / f"{int(number):02d}.txt"
        text = (excerpt_with_context(words, transcript.parse_time(start), stop, context) if context
                else transcript.excerpt(words, transcript.parse_time(start), stop))
        path.write_text(text + "\n", encoding="utf-8")
        written.append(path)
    return written


def copy_reference(notes_dir: Path, article_dir: Path) -> list[Path]:
    originals = {item["original"] for item in review.list_items(notes_dir, article_dir)
                 if item["original"]}
    target = article_dir / REFERENCE_DIR
    target.mkdir(parents=True, exist_ok=True)
    return [Path(shutil.copy2(src, target / src.name)) for src in sorted(originals)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    for name in ("slide-excerpts", "chapter-excerpts"):
        p = sub.add_parser(name)
        p.add_argument("whisper_json", type=Path)
        p.add_argument("source", type=Path)
        p.add_argument("--out", type=Path, required=True)
        if name == "chapter-excerpts":
            p.add_argument("--context", type=int, default=0, metavar="N")
    p = sub.add_parser("reference")
    p.add_argument("notes", type=Path)
    p.add_argument("article", type=Path)
    args = ap.parse_args()

    if args.command == "slide-excerpts":
        files = slide_excerpts(args.whisper_json, args.source, args.out)
    elif args.command == "chapter-excerpts":
        files = chapter_excerpts(args.whisper_json, args.source, args.out, args.context)
    else:
        files = copy_reference(args.notes, args.article)
    print(f"{len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
