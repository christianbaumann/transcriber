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

## Podcast mode (after the first run)

Based on [notes.md](notes.md) (findings of task 01). Decided 2026-12-01.

```
 step 0  contact sheet ──► screen content? ──no──► skip steps 3, 5; header still frame
                                            └─yes─► slice as before
 step 4  transcript ──► NEW speaker-turn pass ──► work/speakers.md
                                    │
                   ≥2 voices with substance, or user said "podcast"
                                    ▼
                               PODCAST = true
 step 7  outline: YouTube chapters as frame, boundaries at turn starts, podcast Q&A rule
 step 8  chapter-excerpts with 1 paragraph context each side; writers read SPEAKERS
 step 9  edit: header still frame, attribution check against SPEAKERS
```

Interfaces:

| Name | Meaning |
|---|---|
| `PODCAST` | orchestrator flag; true when the user says "podcast" or `speakers.md` lists 2 or more people with substantive turns |
| `SPEAKERS` | `$WORK/speakers.md`: people (name, role, source of the name), then one line per turn `[HH:MM:SS] <name> (named\|likely\|unknown)`, plus Whisper misspellings; format of the FutureLab precedent |
| `YT_CHAPTERS` | `$WORK/yt-chapters.txt`: `HH:MM:SS <title>` per line from `YT_INFO.chapters`; absent when the video has none |
| `HEADER_IMAGE` | `$OUT/images/header.jpg`, one still frame; used when no slides are sliced |
| `chapter-excerpts --context N` | each `NN.txt` gets the N transcript paragraphs before and after its range, marked as context |

### Key Decisions

#### Speaker-turn pass before the outline

- **Decision:** New step after step 4: one subagent reads the transcript and writes `SPEAKERS` (turns with confidence named/likely/unknown). Runs for every recording; chapter writers and the edit pass read it.
- **Reason:** Task 01: without labels, writers mixed host and guest three times, also with only 2 voices. The pass costs one subagent.
- **Trade-offs:** Rejected: diarization (pyannote) in `transcribe.py` (new dependency, Hugging Face token, more setup); edit-pass-only check (fixed only the spots named in its brief).

#### Chapter boundaries at turn starts, excerpts with context

- **Decision:** Outline brief: a range boundary falls on a speaker-turn start from `SPEAKERS`, never inside a turn. `pipeline.py chapter-excerpts --context 1` adds one paragraph (`transcript.split_paragraphs`) of context before and after each range.
- **Reason:** Task 01: chapters ended mid-sentence; a point fell between two chapters and both dropped it.
- **Trade-offs:** Context lets writers repeat the neighbour's point; the brief says context is for reading only, and the edit pass removes duplicates as before. Rejected: overlap alone (turn still split); edit-pass repair (needs a hand-made list).

#### Spelling sources without slides

- **Decision:** Besides slide notes: `YT_INFO.title`, `YT_INFO.description` and the `--initial-prompt` terms. Any other correction is listed in the writer's report, not applied.
- **Reason:** Task 01 corrected "Cloud Code" from model knowledge, which the writing rules forbid.
- **Trade-offs:** Obvious ASR errors not in those sources stay in the text until the review. Rejected: model knowledge for well-known names (no way to check); transcript only (keeps errors the description already fixes).

#### Detection: contact sheet for slicing, voices for podcast mode

- **Decision:** Two independent switches. Step 0: a contact sheet (one frame every 90 s, `ffmpeg ... tile=5x4`), read by the orchestrator, decides slicing: no screen content (slides, IDE, browser) skips steps 3 and 5 and uses `HEADER_IMAGE`. `PODCAST` is set when the user says "podcast" or the speaker-turn pass finds 2 or more people with substantive turns.
- **Reason:** A podcast can show screens; a talk can have two speakers (Dragons reference talk). Slicing and attribution are separate questions.
- **Trade-offs:** A talk with two speakers gets podcast attribution rules (names in place of "the speaker"), which is right for it. Rejected: YouTube metadata (no reliable marker).

#### What `PODCAST` changes in the briefs

- **Decision:** Writing rules: attribution by name from `SPEAKERS`; host questions folded into the flow; host named only with substance. Outline brief: `YT_CHAPTERS` as frame when present (also for talks); `Not in article` holds teaser, intro, greetings, goodbye, promotion; the Q&A rule applies only to an audience Q&A. Edit brief: `HEADER_IMAGE` below the info area when there is no title slide.
- **Reason:** These prompt additions worked in task 01 (see notes.md table).
- **Trade-offs:** None new.

#### Info sources for podcasts

- **Decision:** Order: spoken intro, then `YT_INFO.description`, then text in the video (backdrop, lower thirds). The channel (`YT_INFO.uploader`) counts as the host's name when the intro or description does not name the host; it is marked for review, never used for the guest.
- **Reason:** Task 01: the intro named podcast, conference and guest; the backdrop disagreed with the intro; the host was named only by the channel, and the user confirmed it.
- **Trade-offs:** A channel that is not the host's own (a conference channel) gives a wrong host; the review page catches it.

#### Podcast eval

- **Decision:** The first case becomes a reference recording `testdata/talks/software-testing-unleashed-bolton/` with `talk.json` and a hand-checked `topics.md` (YouTube chapters plus key claims, each with its speaker). `grade.py` grades topic coverage and attribution for recordings without a deck.
- **Reason:** No deck to compare against; coverage and attribution are what failed or nearly failed in task 01.
- **Trade-offs:** `topics.md` needs a manual pass by the user. Rejected: YouTube chapters only (no attribution check); no eval.
