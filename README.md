# PlexConcert v2

The owner's professional site, www.plexconcert.com: team training, executive coaching and the AI
four-week training program, for companies. Same style as andreas.com.py; the hero keeps the original
PlexConcert animation (`assets/js/plex-animation.js`, from `~/Desktop/dev/website`, the old site; since 2026-12-16 only one team is lit at a time).

## Build and preview

    python3 build.py                                   # writes site/ (no dependencies, Python 3.11+)
    cd site && python3 -m http.server 8792 --bind 127.0.0.1

Port 8765 belongs to the owner's anchortrainer app; 8790 is used for andreas.com.py previews.

## Layout

- `build.py`: the frame (bar, language menu, footer), the home and privacy pages, `llms.txt`, sitemap, link check.
- `training.py`: the training program page and its two demos (learner, HR), moved here from andreas.com.py on
  2026-12-15. Both demos run in demo mode: sample data, a demo bar, unfinished features greyed out with "soon".
- `text/home/<lang>.json`, `text/training/<lang>.json`: every text, same keys in every language. `en.json` is the
  source; `es`, `fr`, `pt` have no native review yet.
- `assets/lesson-6/`: the real sample lesson 6 (German, with the two designed course voices), copied unchanged from
  `~/Desktop/dev/ai_training/content/ai-right-way/production/samples/lektion-06/` (commit 04afa08; without `voice.yaml`
  and `audio/index.json`). Served at `/training/lesson-6/`. When the lesson changes there, copy it again.
- `assets/lesson-6-en/`: the same lesson in English (owner, 2026-12-17), copied from `samples/lesson-06-en/` (commit e95c20b) in the same
  repo, same voices speaking English. Served at `/training/lesson-6-en/`. The German pages open the German lesson; en, es,
  fr and pt open the English one. The English text has had no native review.
- `assets/previews/`: preview pictures of both demos, computer and phone, per language, shown in the demo cards. Made by
  `tools/make_previews.py` from the built site served on localhost (needs Playwright and `cwebp`).
- `assets/base.css`: the CSS of andreas.com.py's company page; `assets/fonts/`: its two fonts.

Addresses: `/` (en), `/de/`, `/es/`, `/fr/`, `/pt/`; under each: `privacy/`, `training/`, `training/learner/`,
`training/hr/`. Plus `/llms.txt` (whole site) and `/training/llms.txt` (the program in detail).

## Decisions (owner, 2026-12-15)

- Wording: permissive, not imperative ("You can ...", "You are welcome to ..."); buttons name the thing ("Pilot for
  your team"). Short working buttons in the demos and forms stay direct.

- Offer: team training, executive coaching, AI training program (renamed from workshop / coaching for leaders, 2026-12-15). No retreats.
- The old site's numbers (200+ teams, 96 %, 85 % rebook) and testimonials were not real: dropped. Nothing here
  claims results, client numbers or certifications.
- The training program lives only here; andreas.com.py's company page links to it.
- Five languages: en, de, es, fr, pt (Brazilian Portuguese).

- Logo (2026-12-15): four connected dots around one that glows, drawn by `mark()` in `build.py`; the glow breathes
  on the home page. The owner tried a coin-like PC logo and dotted letters: not wanted.
- The training app will be hosted in Switzerland (2026-12-15).
- Training page chapter "Fitted to your company" (2026-12-17): a company's policies, examples, information and
  per-group additions on top of the 21 lessons. Shown as a concept until it is built.
- The learner demo shows lesson 6 "What AI is" (2026-12-17). "Start lesson 6" opens the real lesson as its own page, full
  screen on computers and phones alike (owner, 2026-12-17: on a computer it should be the computer layout, without
  scrolling); the browser's back button returns to the demo step, which offers "Finish lesson". German on the German page,
  English on all others (2026-12-17).

## Before going live

1. **Legal notice and privacy policy.** The company is named since 2026-12-17: PlexConcert LLC, Wyoming, filing ID
   2026-001908435, address 5830 E 2nd St, Ste 7000 #33668, Casper, WY 82609 (footer, privacy page, `llms.txt`). Still missing
   for an EU legal notice: the person who represents the company and a contact email; the full privacy policy also follows.
2. **Contact form.** It posts to the owner's worker at `api.andreas.com.py/contact`. Its source
   (`~/Desktop/dev/andreas_com_py_v2/worker/src/index.js`) now allows `https://www.plexconcert.com` and
   `https://plexconcert.com`; the worker must be redeployed (`wrangler deploy`) before the form works here.
3. **Domain.** www.plexconcert.com is currently served by the old site's repository (`~/Desktop/dev/website`,
   CNAME). Remove the custom domain there first, then set it on this repository's GitHub Pages (source: GitHub
   Actions; `.github/workflows/pages.yml` builds and publishes `site/`).
4. Native review of the Spanish, French and Portuguese texts.

Publishing takes the owner's explicit "publish".

**Night mode** follows the device until someone uses the button in the bar; only that choice is kept (localStorage, named in the privacy text).
Colours are variables in `assets/base.css`, the night values are in `build.py`. New CSS uses the variables, never fixed light colours.
The certificate stays light, like paper.
