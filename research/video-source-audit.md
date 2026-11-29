# Video source access audit

**Checked:** 2026-11-29

## What was checked

- Opened six supplied YouTube URLs through the available web reader: `7FU98O0JLHs`, `_ZSrFN_ayZs`, `FtC38UkSVkA`, `-bv2xKQzZio`, `Bu4hShtK7o8`, and `85Avki4ihNE`.
- The reader returned a title for `7FU98O0JLHs` (“Turn Claude Into A Design GENIUS In 3 Simple Steps”), but exposed no playable video, transcript, or substantive on-page content. The other five direct reads failed with cache/fetch errors.
- Exact-ID search queries for four of those videos returned no results.
- Attempted AI video analysis for the 11 remaining video IDs in `knowledge-base/video-references.md` using `research/analyze-user-videos.ps1`. The executable was present, but every run failed with: `desktop utility host endpoint is not configured`. The corrected script now avoids saving failures as analysis files.

## Limits and handling

This did not verify the content of any linked video. The 10 files currently in `research/videos/` and corresponding files in `research/raw/` are prior AI-generated analysis notes, not verbatim transcripts or independently confirmed evidence. Keep creator/title/feature/install-command claims from those notes provisional until the original video or an authoritative source can be inspected. Do not use their quotes or timestamps as verified attribution.

The source list remains useful as a research queue. To continue, configure the video analyzer endpoint or obtain accessible captions/transcripts, then record the video inspected, access date, direct observation/timestamp, confidence, and any independent primary-source verification. The reference list is in [knowledge-base/video-references.md](../knowledge-base/video-references.md); methodology is in [research provenance](README.md).
