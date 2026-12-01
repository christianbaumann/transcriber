---
datetime: 2026-12-01T18:46:45+01:00
author: Christian Baumann
tags: [podcast, transcribing-talks, article-writing, outline]
---

# Podcast input for transcribing-talks

Turn a recorded podcast (video or audio, host plus guests) into the same kind of article as a talk: content by topic, not the conversation's question-answer sequence.

First case: [Simple Output Checks Are Hopeless Against Language Models](https://www.youtube.com/watch?v=LehZiklyxV4), EuroSTAR Community Podcast, Michael Bolton (guest), Richard Seidl (host), 27:29.

- Video: `out/youtube/Simple_Output_Checks_Are_Hopeless_Against_Language_Models-[LehZiklyxV4].mkv` (plus `.info.json`)
- Run folder: `out/simple-output-checks-are-hopeless-against-language-models-lehziklyxv4/`
- Pipeline: [SKILL.md](../../../.claude/skills/transcribing-talks/SKILL.md), briefs in [article-writing.md](../../../.claude/skills/transcribing-talks/references/article-writing.md)
- Multi-speaker precedent: FutureLab panel speaker map, `out/agiletd-futurelab-pruggern-2026-agiletd-2026/work/speakers.md`

## Where the pipeline assumes a talk

```
step 3 slice ──► 5 slide notes ──► 7 outline ──────────────► 8 chapters ──► 9 edit ──► 10 review
     │                │                 │                         │                       │
  no slides     nothing to read   frame from section       "the speaker"            items come
  in a podcast                    slides; Q&A dropped      (one person)             from slide notes
```

The video of the first case: one fixed camera, two people at microphones, podcast backdrop. No screen share, nothing for the slicer.

What already fits: the outline brief's fallback ("With no such slides, take the frame from the transcript") and the chapter brief's "in the order that teaches best, not in speaking order".

## Approach

```
 now                                        later
 ┌────────────────────────────┐            ┌──────────────────────────────┐
 │ one-off run, first case    │  notes.md  │ podcast mode in the skill    │
 │ adjustments in subagent    │ ─────────► │ design + tasks, eval on the  │
 │ briefs only, skill files   │            │ first case                   │
 │ unchanged                  │            └──────────────────────────────┘
 └────────────────────────────┘
```

## Run adjustments (first case)

| Step | Talk pipeline | This run |
|---|---|---|
| 3 Slice, 5 per-slide | slicer, one subagent per slide | skipped |
| 6 Info area | title slide, intro, YT metadata | intro, YT metadata, backdrop text as title-slide source |
| 7 Outline | frame from section slides or transcript; Q&A dropped | frame from YouTube chapters; Q&A rule off |
| 8, 9 Chapters, edit | "the speaker" | guest and host by name |
| 9 Edit | title slide below info area | one still frame below info area |
| 10 Review | info area plus re-created items | info area only |

## Key Decisions

### One-off run first, podcast mode later

- **Decision:** Run the first case now with adjusted subagent briefs. Record what works and what fails in `notes.md` in this folder. Design the permanent podcast mode from that.
- **Reason:** What a podcast article needs (attribution, structure, images) is unknown. One real run answers it faster than a design up front.
- **Trade-offs:** Two passes. Rejected: one-off only (not reusable, the next podcast needs the same manual changes); podcast mode first (design without evidence).

### Skip slicing and per-slide processing

- **Decision:** Skip steps 3 and 5: no `slices/`, no slide notes, no `imagemagick.log`.
- **Reason:** Contact sheet (one frame every 90 s) shows talking heads only, no screen.
- **Trade-offs:** A podcast with screen shares needs the slicer. Mode B decides per run, e.g. from a contact sheet.

### One still frame as header image

- **Decision:** One frame of the video below the info area, in place of the title slide.
- **Reason:** Shows who speaks. Cheap: one `ffmpeg` call.
- **Trade-offs:** Rejected: no image (also acceptable; user marked video and screenshots as optional).

### YouTube chapters as the outline frame

- **Decision:** The `.info.json` description has 8 chapters with timestamps. The outline agent starts from them, merges or splits to fit the transcript, and renames them by content.
- **Reason:** Existing structure by the publisher, aligned with the audio.
- **Trade-offs:** Chapters may be marketing titles ("Haiku 4.5 goes off the rails"); renaming by content handles that. Rejected: frame from the transcript alone.

### Q&A rule off

- **Decision:** The outline brief's rule "A Q&A is never a chapter" does not apply. `Not in article` holds only greeting, intro, outro and promotion.
- **Reason:** A podcast is all questions and answers; the rule would drop the episode.
- **Trade-offs:** None for this run. Mode B must tell an episode's audience Q&A (if any) from its main conversation.

### Content by topic, not interview format

- **Decision:** Same article structure as for a talk. Host questions go into the chapter flow and do not appear as questions. A host contribution with substance is named ("Seidl adds ...").
- **Reason:** User reads for content, not for the conversation.
- **Trade-offs:** Loses the dialogue character. Rejected: question-answer format.

### Attribution by name, no speaker map

- **Decision:** Replace "the speaker" with the person's name ("according to Bolton"). Host and guest are identified from the transcript intro. No `speakers.md`.
- **Reason:** Two voices, one guest carries the content. Whisper has no speaker labels, but roles are clear from content.
- **Trade-offs:** Panels and multi-guest episodes need a speaker map as in the FutureLab precedent. Rejected for this run: overkill.

### Info area values

- **Decision:** `speaker`: "Michael Bolton (guest), Richard Seidl (host)" when the intro confirms both. `event`: "EuroSTAR Community Podcast", from the backdrop, counted as a title-slide source. `title`: YouTube title.
- **Reason:** No title slide; the rules forbid the uploader alone as speaker (a channel, not a person).
- **Trade-offs:** Backdrop text as a source is new; mode B must say which video text counts.

### Review page for the info area only

- **Decision:** Run `review.py` with no items, as the user gate for the info area. Check first that it accepts an empty notes folder.
- **Reason:** Keeps the user's confirmation of the info values.
- **Trade-offs:** Rejected: skip the gate and accept `info.json` unconfirmed.

## Open for podcast mode

- How the skill detects a podcast (user says so, YouTube metadata, contact sheet)
- Speaker map threshold: from how many voices
- Which video text counts as an info source (backdrop, lower thirds)
- Eval: ground truth for the first case (no deck to compare against)
