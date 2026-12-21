# Third-party material

Everything below keeps its own licence. The MIT licence in [LICENSE](UPSTREAM-LICENSE) covers only the skill text and code
written for this project.

## Libraries and code

- **three.js** (MIT, (c) 2010-2026 three.js authors): vendored builds keep their licence file beside them.
- **GSAP** (GreenSock standard no-charge licence): installed from npm or loaded from jsDelivr at render time; not vendored.
- **HyperFrames** (HeyGen): run with `npx hyperframes@0.8.210`; not vendored.
- **d3, d3-geo, topojson-client, world-atlas** (ISC): installed from npm by the skills that use them; not vendored.
- **playwright-core** (Apache-2.0) and **ffmpeg-static** (GPL-3.0-or-later, downloads an ffmpeg binary): npm
  dependencies of the engine; not vendored.
- **pdoom-video** by Giacomo Magnanini (MIT, (c) 2026, https://github.com/mexicat/pdoom-video): the music-video app and
  the lyric aligner in `generative-music-video`, and the apps in `footage-music-video` and `world-briefing-music-video`,
  started from it. Its licence is in each of those folders as `LICENSE-pdoom-video`.
- **RRDBNet** upscaler architecture in `tools/sr_upscale.py` (guardian, zeythar) follows Real-ESRGAN / BasicSR by
  Xintao Wang et al. (BSD-3-Clause).
- **ultralytics** (YOLO11, AGPL-3.0) is an optional install for `footage-music-video/scripts/track.py`; not vendored.

## Models (run locally, not included)

- **Kokoro-82M** (Apache-2.0): the narrator voices.
- **Qwen3-TTS VoiceDesign** (Apache-2.0) with the **Chatterbox** voice encoder (MIT): the series voices (guardian, zeythar).
- **MiniMax-Music** songs (owner-generated) and **Qwen-Image** plates were used in finished films only; neither ships here.

Every music bed and sound effect that ships was synthesised in code (numpy); no sound samples are included.

## Fonts

Bundled `.ttf` files come from Google Fonts (github.com/google/fonts): SIL OFL 1.1, or Apache 2.0 for Roboto Mono and
Permanent Marker. Some are static instances cut from the variable fonts. Every folder with font files has a
`FONT-LICENSES.txt`; the full texts are in [licenses/](licenses). The engine downloads its own fonts with
`engine/fonts/get_fonts.py`.

Stroke fonts (SVG) in the music-video apps: the **EMS** fonts by Sheldon B. Michaels (SIL OFL 1.1) and the **Hershey**
fonts by Dr. A. V. Hershey (U.S. National Bureau of Standards; data format by James Hurt, Cognition, Inc.), both in SVG
conversions by Windell H. Oskay / Evil Mad Scientist. The Hershey acknowledgement stays in each SVG's metadata.

## Data and imagery

- **Natural Earth** (public domain): coastlines, borders and land dots in the map, globe and gold-studio kits.
- **NASA Blue Marble Next Generation** (public domain): the globe texture and patches in `explainer-satire-globe`.
- **Sentinel-2 cloudless 2016 by EOX IT Services GmbH** (contains modified Copernicus Sentinel data 2016, CC BY 4.0):
  fetched at run time by `explainer-marker-map`; no tiles ship. Keep the credit line in each film.
- Facts in the samples are cited in each sample's `FACTS.md`; no third-party text or images are copied.
- Key art and characters for *The Guardian & the girl* and *Conversations Beyond Time* are the owner's own
  ((c) Safiullah Rahu), published here with the skills that make the series.

## Formats studied

Each format was measured frame by frame from public videos, for learning. These are unofficial studies, not affiliated
with or endorsed by anyone below. No footage, frames, audio or artwork of theirs is included, and every sample film
tells an original story.

| skill | studied from |
|---|---|
| explainer-saas-ui | product films for Notion, Marvin AI, Synoptix, Membrain Elevate (What a Story), Clay and Microsoft 365 Copilot |
| explainer-launch-promo | launch films by Timeliner / Flash Motion, What a Story (KGeN, Kartel), Clay and Microsoft 365 Copilot |
| explainer-flat-character | 'Welcome to Loomly', Dropbox 'Build the Future' and 'What is Ahrefs?' |
| explainer-collage-brand | HubSpot 'Video Has Changed' |
| explainer-kurzgesagt-style | the 2017-19 'neon night' look of Kurzgesagt - In a Nutshell |
| explainer-ted-ed | TED-Ed lessons |
| explainer-infographics-show | The Infographics Show |
| explainer-school-of-life | The School of Life films |
| explainer-vox | Vox explainers |
| explainer-crashcourse | CrashCourse animated segments |
| explainer-veritasium | the animated blocks in Veritasium videos |
| explainer-big-think | Big Think videos |
| explainer-cleo-abram | the animated inserts in Cleo Abram's 'Huge If True' |
| explainer-mark-rober | the animated inserts in Mark Rober's videos |
| explainer-clean-vector | 'Reddit's New Mobile App' (2016) and 'What is Ahrefs?' |
| explainer-isotype-narrative | 'The Crisis of Credit Visualized' (Jonathan Jarvis, 2009) |
| explainer-stick-figure | 'Tea Consent' (Blue Seat Studios, 2015) |
| explainer-3d-diorama | 'Let's Talk About Soil' (RIFS Potsdam) and 'Munters Service Agreements' |
| explainer-map-documentary | Hoog, 'The $41 Billion Plan for Tokyo' |
| explainer-dossier-editorial | an excerpt of a programme posted on X by @goshenggo |
| explainer-survival-scenario | an Instagram survival-story series by @survival.stories_en |
| explainer-rules-horror-3d | play.malo's 'Subway' rules-horror series on Instagram |
| explainer-riddle-cutaway | an Instagram riddle reel by @oddlinearchive |
| explainer-line-essay | an Instagram reel by @i7_____nr |
| explainer-marker-map | the map-explainer look of Johnny Harris and RealLifeLore |
| explainer-choice-night-story | an Instagram series by @oddhourtales |
| explainer-twist-tale | the Ricks Clips YouTube Shorts |
| explainer-dark-parable | an Instagram reel by @unkindtruth_ |
| explainer-glow-story | an Instagram reel by @4k.tv |
| explainer-money-news-3d | an Instagram finance-news reel |
| explainer-gold-studio | an Instagram reel by @moneydecoded.au |
| explainer-layer-stack | an Instagram reel by @virex.explains |
| explainer-sim-flight | an Instagram reel by @detailfuse |
| explainer-retro-desktop | an Instagram reel by @rick.theengineer |
| explainer-math-race | an Instagram maths reel by @matheorem.s |
| explainer-kinetic-word-edit | an Instagram lyric edit by @themotionaddict_ |
| explainer-quote-collage-edit | an Instagram edit by @ebiko_editz |
| explainer-lofi-mascot-lines | an Instagram reel by @sadgoose42 |
| explainer-satire-cartoon | an Instagram reel by @potatocrimesofficial |
| explainer-data-cards | an Instagram reel by @fidato_09 |
| explainer-psa-reel | an Instagram reel by @sciencetein and @kashur_scientist_urdu |
| explainer-paper-trail | an Instagram reel by @belltakesocial |
| footage-music-video | the motion design of anabology's ESCAPE VELOCITY (concept only) |
