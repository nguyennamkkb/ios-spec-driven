# SEARCH-BRIEF: MoodTracker Stage-3 visual research

## 1. Muốn tìm cái gì

Visual grounding for three concept directions (see `specs/moodtracker/Design_Direction.md` §1):
mood-logging micro-interactions, calendar-canvas review surfaces, and guided
check-in/onboarding flows. Goal: sharpen Identity Statements and anti-default
alternatives with real-world metaphor/mood references — NOT behavior sources,
NOT assets (contract `_visual-research.md` fences 2/3/4).

## 2. Batches

| Batch | Serves | Queries |
|-------|--------|---------|
| b1-thumb-instrument | Concept-A (action-first instrument) | mood tracker app ui minimal; one tap mood log micro interaction |
| b2-pixel-canvas | Concept-B (spatial calendar canvas) | year in pixels habit tracker; mood calendar app ui |
| b3-guided-checkin | Concept-C (guided conversation) | wellness onboarding flow mobile; daily check-in app ui calm |

## 3. Tiêu chí chọn (theo thứ tự)

1. Brief fit: hero visual expresses the batch's metaphor (instrument / canvas / conversation).
2. Correct type: real app UI screenshots or UI-concept shots, not stock photos or pure illustration.
3. No watermark, ad overlay, or device-mockup chrome dominating the frame.
4. Resolution usable at 736x (>20KB).
5. Dedupe: same pin_id or same content keeps one.

## 4. Quy ước file

Pipeline home `specs/moodtracker/references/visual-research/bN-<slug>/`;
filenames `{prefix}_{index:02d}_{sanitized_title}.jpg`; survivors get
`_keep` / `_maybe` suffixes via `pinterest_finalize.py` only.
