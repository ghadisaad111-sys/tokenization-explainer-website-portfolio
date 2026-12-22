# Explainer Videos and Website Work: Public Portfolio Version

> **Portfolio copy, not company material.** This repository documents work I
> did in December 2026 for a Saudi company working on tokenization and
> structured capital for businesses. The company is not named, and **all
> content here is dummy content**: the demo video's brand name, text and
> contact details are invented. The code is a cleaned copy kept for
> documentation; it is not the company's videos or live website.

## Project Overview

The company needed short explainer videos for YouTube, social media and its
homepage, and a cleaner, easier-to-read website. I worked on both:

- **Explainer video series:** 14 new videos (about 30 to 120 seconds each)
  and 2 existing videos remastered in 4K with the new logo. Most were built as
  animated web pages that play like a video for review and render to MP4 once
  approved.
- **Website (Squarespace):** a site-wide design pass, content updates prepared
  on hidden draft pages for management review, and fixes to the application
  form's offer preview.

## Project Objectives

- Explain finance and tokenization ideas in short videos with on-screen text
  only, in one consistent series style.
- Make review fast: managers watch a preview in a browser, send changes, and
  get a new version in minutes.
- Export approved videos to MP4 in 1080p or 4K without a video editor.
- Give the website one font, a clear type scale, even spacing, readable
  colours and a working phone layout.
- Prepare every website change so visitors see nothing until management
  approves it.

## Technologies Used

| Area | Tools |
| --- | --- |
| Animated explainers | HTML, CSS, JavaScript, SVG (a custom timeline player) |
| Video rendering | Node.js, Puppeteer, headless Chromium, ffmpeg (H.264, up to 4K) |
| Early videos | Python, Pillow, pycairo, ffmpeg |
| Website | Squarespace 7.1, Custom CSS, page Code Injection |
| Application form | JavaScript in the browser, Make webhook, html2canvas and jsPDF |
| Testing | Headless Chromium checks at desktop and phone widths |
| Working method | Written briefs, review rounds, development with an AI coding assistant |

## System Architecture

```mermaid
flowchart LR
    subgraph Explainer videos
      A[Written brief: scenes, exact text, timings] --> B[HTML and SVG scenes]
      B --> C[One timeline drives every element]
      C --> D[Preview page with player controls]
      D --> E[Management review and changes]
      E --> B
      D --> F[Headless Chromium, frame by frame]
      F --> G[ffmpeg: MP4 1080p or 4K]
    end
    subgraph Website
      H[Custom CSS, editor-only preview] --> I[Approved design]
      J[Hidden draft pages] --> K[Approved content]
      L[Application form] --> M[Make webhook: reference number]
      L --> N[Offer preview and PDF in the browser]
      M --> N
    end
```

- **Timeline:** every animation is one entry (element, start, length, from,
  to, easing). The frame at any moment is a pure function of time, so the
  player can jump anywhere and the renderer can step through it exactly.
- **One file per video:** a build script inlines icons and images, so each
  preview opens from disk or a chat attachment without a server.
- **Website safety:** CSS is scoped to the Squarespace editor until approval,
  and new text lives on disabled page copies that visitors cannot open.

## My Role & Contributions

I worked on this project with the company's management. Together we:

- **Video series:** turned written briefs into 14 explainer videos with the
  exact on-screen text, a fixed corner logo, a social outro and one consistent
  character set, then ran the review rounds (text, timing, cuts, characters).
- **Review and export:** delivered every video first as a browser preview
  with play, pause, scrub and scene buttons, and exported MP4 only after
  approval. Remastered two existing videos to 4K with the new logo.
- **Quality checks:** checked every video in headless Chromium for script
  errors and text running off the frame, and kept each line on screen long
  enough to read (at least about 4.5 seconds).
- **Website design pass:** one font across the site (Inter, the closest free
  match to the logo), a type scale, even spacing, accessible contrast and
  mobile fixes, tested on 14 pages at desktop and phone widths.
- **Website content:** applied the approved text changes to hidden copies of
  six pages, and showed new form field names with a display-only layer so the
  scripts and automation that read the old names kept working.
- **Offer preview:** fixed a reference number that could repeat for the same
  email, hid leftover thank-you text, made the offer and its PDF larger and
  sharper, added a layout that follows the approved templates, and ran real
  test submissions.

**How the work was done:** I worked from the briefs and management feedback,
directed the changes, reviewed and tested every version, and used an AI
coding assistant to write most of the code (video pages, render scripts, CSS
and form scripts). The Make scenarios and the original form scripts existed
before my work and are described here only for context.

## Key Features

- Animated explainer player on a fixed 1920x1080 stage that scales to any screen
- Timeline animation: fade, slide, scale, rotate, bar fill and line drawing
- Player controls: play, pause, restart, scrub with scene marks, scene
  buttons, full screen and keyboard shortcuts
- Headless render to MP4 at 30 fps, 1080p or 4K
- Seamless loop option for a muted homepage hero video
- Site-wide CSS pass with an editor-only preview and one-step rollback
- Display-only field labels that keep form automation working
- Offer preview with reference lookup, PDF download and a saved copy

## Repository Structure

```
video/
  src.html      the demo video's source: scenes, styles and timeline
  build.py      inlines icons into one self-contained HTML file (demo/index.html)
  render.mjs    headless Chromium + ffmpeg renderer (1080p or 4K MP4)
website/
  design-pass.css          cleaned copy of the site-wide CSS
  editor-only-preview.css  the pattern for previewing CSS in the editor only
demo/
  index.html      the built demo player with dummy content
  demo-1080p.mp4  the same demo rendered with render.mjs
docs/
  video-engine.md          how the player and the renderer work
  website.md               design pass, draft pages, form labels, offer preview
  public-version-notes.md  what was replaced, removed or left out
  screenshots/             frames from the demo
```

## Running the Demo

Live demo (GitHub Pages, dummy content only):
https://ghadisaad111-sys.github.io/tokenization-explainer-website-portfolio/demo/

Or open `demo/index.html` in a browser (or serve the folder with any static
server, for example `python3 -m http.server` inside `demo/`).

- The demo is a 34-second video, "Brief to Video", with a fictional brand
  name ("DemoBrand"), invented text and placeholder contact details. It uses
  the same player, styles and colours as the real series.
- Click the video or press Space to play or pause, R to restart, and the
  arrow keys to skip 5 seconds. The buttons under the bar jump to each scene.
- To rebuild after editing `video/src.html`: `python3 video/build.py`.
- To render an MP4: `npm i puppeteer-core`, then
  `CHROME=/path/to/chrome node video/render.mjs demo/index.html` (add
  `--scale 2` for 4K).

## Screenshots

Taken from the demo in this repository (dummy content only, not from the
company's videos).

**Intro scene**

![Demo intro scene](docs/screenshots/demo-intro.jpg)

**Content scene with an animated visual**

![Demo content scene](docs/screenshots/demo-build.jpg)

**Takeaway scene**

![Demo takeaway scene](docs/screenshots/demo-takeaway.jpg)

**Preview player with controls**

![Demo player with controls](docs/screenshots/demo-player.jpg)

## Limitations and Future Improvements

- Rendering takes screenshots frame by frame, so a 1080p minute takes several
  minutes to export; a GPU or parallel workers would speed it up.
- Videos have no audio track; music is added afterwards.
- Squarespace has no draft mode or API for Custom CSS and Code Injection, so
  changes are pasted by hand and previewed with the editor-only pattern.
- Possible next steps: a shared template so new videos start from one file, and
  automatic checks for text overflow on every build.

## What Is Not Included

The company's videos, logo, character art, fees and offer terms, new website
text, live form and offer code, Make scenarios and internal links are not
part of this repository. See `docs/public-version-notes.md` for the full list.

## Disclaimer

This is a documentation and portfolio copy. All demo content is fictional.
It is not connected to, and does not represent, the company's videos, live
website or systems.

## Usage

No licence is granted. The code is shared for viewing as part of a
portfolio only; please do not copy or reuse it.
