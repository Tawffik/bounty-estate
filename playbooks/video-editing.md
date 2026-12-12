# Playbook: video editing

**Researched 2026-12-06.** Stale when the platform specs change, or when the survey evidence below is superseded.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Videos analysed for what a developer audience sees | 49 videos from 43 companies; the screen and the script are what is judged | [R] | https://advids.co/blog/developer-tool-demo-videos-code-on-screen |
| Developer preferences on length and pacing | survey of about 300 developers | [R] | https://hackmamba.io/developer-marketing/how-to-create-developer-video-content/ |

No view-through or conversion data exists for our own output, because there is no output. Any claim about what works
for us is [J].


**What moved: for a technical audience, the screen and the code are the content, and length is not the constraint.**

- **How-to and deep-dive video is what engineers actually watch**, ranked above demos and explainers in the 2026 State of
  Marketing to Engineers survey. https://b2btail.com/2026-state-of-marketing-to-engineers-report/
- **What lands in a developer demo, measured across 49 videos from 43 companies**: the screen and the script are what the
  audience judges, which means code on screen has to be readable, real and legible at phone size.
  https://advids.co/blog/developer-tool-demo-videos-code-on-screen
- **Pacing and narration preferences from a ~300-developer survey**: engineers want the problem and the mechanism, and
  they skip setup. https://hackmamba.io/developer-marketing/how-to-create-developer-video-content/

**What moved for evidence specifically:** a recording of a real terminal or browser, with the timestamp visible, is now
the strongest form of technical proof, and a re-enacted demo is the fastest way to lose a technical audience.

**The trade-off.** A polished edit buys attention for the first five seconds; an unedited screen recording buys credibility with a technical audience. For our work, the second wins and the polish can come later.

**Now outdated.** Animated intros, music over narration, a 60-second logo sting, a demo with no visible failure case, and
captions generated without correction.

**What this means for us.** No edited video exists. When we make one, the format that fits our work is a screen recording
of a real run with real output.

## 2. What excellent looks like

- **Cut for the platform it plays on.** Aspect ratio, safe margins, first two seconds, captions on by default.
- **Audio is mixed, not raw.** Levels normalised, noise removed, music ducked under speech.
- **Captions are accurate and styled.** Real transcript, corrected, timed, and readable at the target size.
- **Colour is consistent across shots.** Same white balance and exposure, one grade.
- **Exports are named and versioned.** Resolution, codec, and which cut, in the filename.
- **The project is reproducible.** A timeline file plus source media plus the export command.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| ffmpeg | free, LGPL/GPL | every operation as a flag, so a cut is repeatable and a caption burn is verifiable | https://ffmpeg.org/documentation.html | no timeline, so a creative edit is slow |
| DaVinci Resolve | free version; Studio $295 one-time | grading and finishing quality that the free editors do not reach, with no subscription | https://www.blackmagicdesign.com/products/davinciresolve; price from `_shared/CAPABILITIES.md` section 6, read 2026-12-06 | it is a desktop application, and the box cannot run it well |
| Shotcut / Kdenlive | free, GPL-3.0 | a non-linear editor on Linux with no licence cost, for the cuts that need eyes rather than flags | https://github.com/mltframework/shotcut, https://github.com/KDE/kdenlive | stability and performance below Resolve |
| Final Cut Pro | $299.99 one-time, or Apple Creator Studio $12.99/mo ($129/yr) | the fastest hand-editing on a Mac, with Motion and Compressor in the same subscription | https://www.apple.com/final-cut-pro/, read 2026-12-06 [V] | Mac only, so it is a hardware decision as much as a software one |
| whisper.cpp | free, MIT | local transcription for captions, so audio never leaves the box | https://github.com/ggerganov/whisper.cpp | short clips only on 1 GB |

**The winner, by job.** Anything scripted or evidential: ffmpeg, because the harness already uses it and a flag list is reproducible. Grading a creative piece: DaVinci Resolve free, and Studio's $295 only if the free version blocks a specific export. Final Cut only if he edits on a Mac he already owns.

**The discriminator.** Does the video have to replay (ffmpeg, hash in the manifest) or does it have to look good (a desktop editor)? A finding needs the first; a channel video needs the second.

**Held, not named.** ffmpeg and the harness are held. No desktop editor is installed, and on 1 vCPU the honest answer is that creative editing happens on his machine, not this one.

**Unsourced.** No measurement of export quality or time across Resolve, Shotcut and Kdenlive on our own footage.

## 4. References to read before working

- ffmpeg filter documentation, the practical reference: https://ffmpeg.org/ffmpeg-filters.html
- YouTube caption and upload specs: https://support.google.com/youtube/answer/2734698
- Platform safe-area and aspect guidance (Reels, Shorts, TikTok): https://support.google.com/youtube/answer/10059070
- Loudness standards, EBU R128 / ITU-R BS.1770: https://www.itu.int/rec/R-REC-BS.1770
- Whisper model and usage: https://github.com/openai/whisper

## 5. Checklist before delivering

1. Aspect ratio and safe margins match the target platform.
2. Audio normalised to a stated loudness; speech clear over music.
3. Captions transcribed, corrected, and checked against playback.
4. Colour consistent across shots.
5. Export named with cut, resolution and codec; master kept.
6. First two seconds reviewed for a reason to keep watching.
7. Project file and source media archived so the edit can be redone.
8. Frames inspected, not just the timeline.

## 6. Where our own work has fallen short

- **No edited video exists in the account.** The capability map says "nothing yet" and that is accurate.
- The pipeline knowledge we do have is scripted media handling: frame extraction and sampled-frame reading are used
  routinely for inspecting video, which is not editing.

