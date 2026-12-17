# Changelog

All notable changes to this project are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format, with [Semantic Versioning](https://semver.org/).
Earlier work is in the git history.

## [Unreleased]

### Added

- Training page: each demo card shows a preview, the demo on a computer with the same demo on a phone in front, in the
  page's language (owner, 2026-12-17). 20 WebP pictures (about 530 KB, loaded lazily) made from the built site by
  `tools/make_previews.py`; run it again when a demo changes. Checked at 1280, 390 and 320 px: no overflow, all pictures load.
- Lesson 6 in English (owner, 2026-12-17), at `/training/lesson-6-en/`: the learner demo opens it on the en, es, fr and pt
  pages (German stays German), and the en/es/fr/pt demo text names English as the lesson language. All 20 recordings
  were transcribed by speech recognition and match the script (about 4.7 MB); no native speaker has read or heard it yet.
- The company behind the site, PlexConcert LLC (Wyoming, filing ID 2026-001908435, from the Wyoming register as the owner pasted it,
  2026-12-17): a line in every footer with a link to the Wyoming register, a "Company" box with the address on the privacy page,
  and a "Company" section in `llms.txt`, in all five languages. The register's search cannot be linked to the entry itself, so the
  link opens the search; the filing ID finds it.
- Training page: chapter "Fitted to your company" (concept, marked as such), in all five languages and in
  `training/llms.txt` (owner, 2026-12-17). The 21 lessons stay the same for everyone; on top, a company's policies
  become short lessons, plus its own examples, its own information (who to ask, approved tools, what never goes into
  an AI) and different additions per group. A box says what is planned for the company's material: only its groups
  see it, it can be removed at any time, hosting in Switzerland, no personal or customer data in it. Nothing of this
  is built yet. Spanish, French and Portuguese have no native review.

### Changed

- Learner demo on a computer: lesson 6 now opens as its own page in the lesson's computer layout, as it already did on
  phones, instead of inside the narrow demo phone, where it still needed scrolling (owner, 2026-12-17). The browser's back
  button returns to the demo step, scrolled to the demo phone, with "Finish lesson" first. The first nine steps checked at
  1280×720 and 1366×768: no scrolling. This replaces the fitted demo phone from earlier the same day; the learner
  preview pictures now show the lesson full screen on a computer.
- HR demo: the group is on lesson 6 now, like the learner demo (owner, 2026-12-17). The demo day moves from Tue, Jan 12
  to Mon, Jan 11, 2027; every sample learner has one lesson less (on track 6 or 5, behind 3 or 2), and "yesterday", a
  Sunday now, became Fri, Jan 8. The four summary counts (35, 10, 5, 0) stay. HR preview pictures made again.
- Learner demo card and the learner demo's description: they now name the lesson plan and the real lesson 6 instead of a
  video that cannot be skipped ahead and a question, which the demo no longer has since it opens the real lesson (2026-12-17);
  es, fr and pt say the lesson is in English.
- Learner demo: "Start lesson 6" and the direct link now open the real lesson 6 (owner, 2026-12-17) instead of a
  mock video and one question: the German sample with voice, drawings, a small game and questions, copied from
  `ai_training`. On wide screens it runs inside the demo phone, on phones (under 700 px) full screen, so nobody needs
  landscape mode. The demo now has 6 steps instead of 7. Clicked through the first steps on desktop and phone, voice
  files load; the sound itself was not listened to. The lesson is German only; the other languages say so.
- Training page and HR demo: where the weekly email to HR is mentioned, it now says that email is not encrypted, in
  all five languages (owner, 2026-12-17). Not yet published.
- Training page: a direct link "Open lesson 6 directly" under the learner demo; the demo opens straight on the
  lesson 6 video (`learner/#lesson-6`) (owner, 2026-12-17).
- Learner demo: the sample lesson is now lesson 6 "What AI is" instead of lesson 7 (owner, 2026-12-17); the plan
  shows 5 of 21 done, and "lesson 7 unlocks tomorrow" at the end.

### Fixed

- Learner demo on desktop: lesson 6 inside the demo phone was 760 px tall, so on a laptop screen one had to scroll the page
  to read it (owner, 2026-12-17). The phone now fits the screen below the step bar, and opening the lesson scrolls it there.
  Checked at 1280×720, 1366×768, 1440×900 and 1920×1080: the whole phone is visible. Learner preview pictures made again.
- Sideways scrolling on phones (owner saw it in Brave on GrapheneOS): the contact form's columns could not shrink
  below the inputs' natural width, so between about 440 and 480 px, and with larger system text on narrower
  phones, the form stuck out past the screen. The columns and inputs may now shrink.
