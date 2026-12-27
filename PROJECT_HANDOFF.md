# Atom Dive — Project Handoff

AI-agnostic source of truth for this repository. Read Section 1 for where things stand; Section 2 is an append-only history.

---

## 1. Current State (Keep Updated)

### Project Overview & Tech Stack
- **Business:** Atom Dive (formerly "AtomStudio"), a software engineering team in Kampala, Uganda. It builds web and mobile apps (also desktop apps and product design).
- **Brand:**
  - Logo text is `~/atomdive` in JetBrains Mono, with `~/` in red or yellow.
  - Headline: "Made in Uganda. / Built for the world."
  - Description (the owner's own wording): "Atom dive is an engineering team in Uganda that partners with founders to turn ambitious ideas into fast dependable products that people love to use. We reduce every product to what matters and finish it with obsessive detail."
- **Contacts:**
  - WhatsApp 0700 203 841 (`wa.me/256700203841`, the main CTA).
  - WhatsApp 0784 119 867 (`wa.me/256784119867`, the floating "Chat with us" button).
  - Address: Kampala, Uganda. There is no team section; the owner asked for it to be removed.
- **Deliverables:**
  1. The marketing website in `site/`.
  2. Poster and advert designs, kept in a Claude Design canvas artifact, not in this repo (see below).
- **Site stack:**
  - Static HTML/CSS/JS with no build step.
  - GSAP 3.12.5 + ScrollTrigger (cdnjs) and Lenis 1.1.13 smooth scroll (jsdelivr).
  - Canvas-drawn vector sun and hills intro (`scene.js`).
  - Fonts from Google Fonts.
- **Brand colours:** yellow `#fcdc04`, red `#d90000`, ink `#140d00`, cream `#fff6dc`, orange `#ff7a45`.
- **Brand fonts:** Archivo (variable width), JetBrains Mono.

### Architecture & Key Files
- **`site/` (production site):**
  - `index.html`. Sections in order: intro/hero → ticker → services accordion (Web, Mobile, Desktop apps, Product design) → `.work` stacked project cards → `#process` timeline "From idea to launch" (STAGE 1–4: Talk, Prototype, Build, Support) → about line → "Let's talk." WhatsApp section → footer "© 2026 Atom Dive · Kampala, Uganda".
  - `core.js` exposes `window.Atom`:
    - `P`: the project data. Each project has id, host, url, line, brief, body, did, stack and a phone flag.
    - `mock(p)`: the screenshot frame markup.
    - `open(id)`: the full-screen case-study overlay.
    - `WA`, `waIcon`, `init(opts)` (Lenis, GSAP and the cursor), and `split`.
    - The floating WhatsApp fab is created in `core.js` with the hard-coded number 0784 119 867.
  - `scene.js`: `Atom.LOGO` and `Atom.scene`, the vector hills and sun canvas.
  - `core.css` + `r2.css`: styles. Screenshots use `.shot` (browser frame) and `.shot-p` (phone).
  - `img/*.webp`: real app screenshots:
    - `pharmaxis(-m)`, `cvcertify(-m)`, `strucal(-m)`, `auditflow`.
    - The CV-Certify verify screen shows **sample data** ("Grace Namuli"), not a real record.
- **Projects shown:**
  - PharmAxis: pharmacy POS, pharmaxis.shop.
  - CV-Certify: certificate verification, https://jamesking-23.github.io/cvcertify/.
  - StruCal: structural calculations, Next.js.
  - Audit Flow: church and organisation audit reports.
  - The source repos (`jamesking-23/pharmaxis`, `cvcertify`, `strucal`, `audit-flow`) were cloned read-only only to take screenshots.
- **Cache busting:**
  - `index.html` loads assets as `core.css?v=N`, `core.js?v=N` and so on.
  - Bump N on every asset change: `sed -E -i "s#\?v=[0-9]+#?v=$(date +%s)#g" site/index.html`. Current value: `1797772516`.
- **Design explorations (archive, not live):**
  - `directions/`: round 1, 10 prototypes. Rejected.
  - `directions2/`: round 2, 10 prototypes. **`savanna.html` is the chosen direction.**
  - `directions3/`: round 3, realistic WebGL intros. Rejected.
- **Hosting:**
  - GitHub Pages via `.github/workflows/pages.yml`. It uploads `site/` on push to `claude/admiring-newton-qagzme` or `main` when `site/**` changes.
  - Live: https://jamesking-23.github.io/AtomDive/
  - The GitHub repo was renamed AtomStudio → **AtomDive**. GitHub redirects the old remote URL.
  - Pages Source must stay set to "GitHub Actions".
  - Vercel project `atomdive` (atomdive.vercel.app) exists but is **abandoned**: unreachable from the owner's network (ERR_CONNECTION_REFUSED) and not updated.
- **Backend, database, API, env vars:** none. No secrets are needed.
- **Posters:**
  - They live in a private Claude Design canvas artifact: https://claude.ai/artifact/NDLnSmd1vfMe5H6VZPBnKx
  - Files are `project/*.dc.html`, each 794×1123 (A4 ratio), with layout in `project/canvas.json`. Screenshots are uploaded as artifact blobs.
  - The owner also edits this canvas directly from its page, so re-read the live files before changing them.
- **Working branch:** `claude/admiring-newton-qagzme`. Don't open PRs unless asked.

### What Works Now & Known Issues
- **Working (last verified 2026-12-20, commit c1d055d):**
  - The site renders without JS errors at 1440px and 390px wide.
  - Project cards stack over each other on scroll, and the timeline line grows as you scroll.
  - The case-study overlay opens without content overlapping: content stays hidden until the background wipe covers the page.
  - Real screenshots and both WhatsApp numbers are in place, and Pages deploys succeed.
- **Posters:**
  - Board 1: 10 brand posters (01 Sunrise … 10 Obsessive detail).
  - Board 2: 5 year-end portfolio adverts (A1 2026→2027, A2 They Googled you, A3 Send a link, A4 New year/New website, A5 Don't start 2027 invisible).
  - A4 now says "50% new year discounts."
  - Poster 03 now reads "WE BUILD WEBSITES." Its services strip still says "Web apps", which the owner may want changed.
  - Board 3: 5 TikTok posters at 1080×1920 (T1 POV: they Google you, T2 50% off, T3 Who gets the call?, T4 3 signs you need a website, T5 We build websites with real screenshots). All push the 50% new year portfolio offer.
  - Sales posters at 1080×1350:
    - 4 package price lists (PkCards, PkRows, PkList, PkTickets).
    - 4 December discount posters with laptop and phone mockups (DecSplit, DecNight, DecFestive, DecTag).
    - 4 case-study posters (ProjPharm, ProjCV, ProjStru, ProjAudit).
    - v3 (current): Blender Cycles renders of modelled laptops and phones showing 5 fictional sample sites (restaurant, salon, school, hotel, shop). The C row is now "Websites by industry" (restaurant, salon, school, hotel), marked "Sample design". The pipeline lives in `marketing/posters/` (see its README).
  - Square posters at 1080×1080, added because the owner wants this format too:
    - 4 package comparisons with 3 tiers each and Business marked "Most popular" (SqPkCream, SqPkDark, SqPkYellow, SqPkRed).
    - 4 discount posters with Blender renders of a desktop, tablet and phone: was 700,000, now 350,000, "5-page business website" (SqDiscCream, SqDiscDark, SqDiscYellow, SqDiscRed).
    - Built by `marketing/posters/gen/sq.py`.
  - TikTok layout (owner's preference): content fills the full height, from the logo at y 130 to a large WhatsApp box ending at y 1800. Text width is x 64–964, and type was enlarged. The owner rejected leaving the bottom ~420px empty for TikTok's caption area.
- **Known gaps:**
  - The posters are not saved in git, and their HTML depends on the canvas runtime and blob URLs.
  - No print-ready PDF or PNG exports yet.
  - TikTok (9:16) versions exist; no square (1:1) versions yet.
  - Some offers in the adverts ("Book before 31 Dec", "New year offer", "50%") are marketing claims the owner chose or must confirm.

### Pricing (set by the owner 2026-12-22)
- **Packages (normal price → December 50% price):**
  - Starter: 700,000 → 350,000. Up to 5 pages, mobile-friendly, contact form, WhatsApp button, social links, basic SEO.
  - Business (most popular): 1,200,000 → 600,000. Up to 10 pages, Google Maps, gallery, blog/news, visitor stats.
  - Online Shop: 2,000,000 → 1,000,000. Products and prices, orders to WhatsApp, advanced SEO, priority support.
- **Bonus on the posters:** "free domain & hosting for the first year". The domain costs about UGX 40–60k a year; hosting can be free for static sites. The owner should confirm this bonus.
- **Market reference (Dec 2026):** Kampala agencies charge about 600k–900k for a basic site and 1.2–2.5M for a standard site.
- **Payment terms:** 50% deposit before work, 50% before launch.
- **Posters:** no Atom Dive web link until it has an official domain; show the contacts only.

### Next Steps
- **Waiting on the owner:** which poster or advert they choose.
- **Then:**
  - A print-ready export: PDF/PNG at A4 or A3.
  - PNG exports of the TikTok posters at 1080×1920, and square 1080×1080 versions for Instagram.
  - Optionally a big "50% OFF" stamp on A4.
  - Optionally change "Web apps" to "Websites" on poster 03.
- **Possible site follow-ups:**
  - A custom domain.
  - Adding the 50% new year offer to the site.

---

## 2. Chronological Session Log (Append-Only)

### 2026-12-20 - Round 1 website directions
- **Goal:** A "premium, best-ever" website for AtomStudio (Kampala), with a tappable projects section and WhatsApp contact. The owner wanted 10 interactive samples to choose from.
- **Changes Made:**
  - Built `directions/` with 10 prototypes: aurora, bento, kinetic, maison, pearl, raw, singularity, swiss, terminal, tide.
  - They share `core.css` and `core.js`, with an `index.html` picker.
- **Decisions & Gotchas:**
  - The owner rejected all 10 as "AI sloppy" and wanted far higher craft.
  - They asked to drop the team section (Ezra, Victa). They liked only the Pearl intro screen.

### 2026-12-20 - Round 2 directions with logo and Pearl-style intro
- **Goal:** 10 new directions using the owner's `~/atomstudio` logo and a Pearl-style intro.
- **Changes Made:**
  - Built `directions2/` (bloom, clay, dusk, ember, equator, harvest, highlands, midnight, nile, savanna).
  - Added `scene.js` (vector sky, sun and hills) and `r2.css`.
- **Decisions & Gotchas:** The owner chose **Savanna** (option 1) with its vector sun and hills.

### 2026-12-20 - Round 3 realistic intros (rejected)
- **Goal:** Try realistic sun, rays and hills instead of vectors (4 samples).
- **Changes Made:** Built `directions3/` (`real.html` and `realsky.js`, WebGL): golden hour, sun rays, misty ridges, acacia plain.
- **Decisions & Gotchas:**
  - Rejected: "let's stick with the vector images."
  - Don't propose photoreal or WebGL intros again unless asked.

### 2026-12-20 - Real site: rebrand to Atom Dive
- **Goal:** Build the production site from Savanna with real content.
- **Changes Made:**
  - Created `site/`.
  - Name Atom Dive, logo `~/atomdive`, headline "Made in Uganda.", the owner's description, web and mobile services, and Kampala, Uganda.
  - WhatsApp 0700203841 and 0784119867.
  - 4 projects in `core.js` `P`: PharmAxis, CV-Certify, StruCal, Audit Flow. StruCal and Audit Flow details were taken from their repos.
- **Decisions & Gotchas:** Use the owner's wording verbatim. Don't invent statistics or clients.

### 2026-12-20 - Stacked project cards and process timeline
- **Goal:**
  - Projects should scroll over each other (Pearl reference).
  - Add a "From idea to launch" timeline with "Stage" in place of "Week".
- **Changes Made:**
  - `.work` section with sticky `.sc` cards in alternating cream and yellow that scale to 0.9 as the next one covers them.
  - `#process` timeline, STAGE 1–4 in red, with the line `#tli` scaled by ScrollTrigger.

### 2026-12-20 - Deploy and hosting
- **Goal:** Deploy the site.
- **Changes Made:**
  - Deployed to Vercel (project `atomdive`).
  - Then added `.github/workflows/pages.yml` for GitHub Pages.
- **Decisions & Gotchas:**
  - vercel.app gave ERR_CONNECTION_REFUSED on the owner's phone (a network block), so we moved to GitHub Pages.
  - The first Pages run failed ("Get Pages site failed") until the owner enabled Pages with Source set to GitHub Actions. Later runs succeeded.
  - The owner renamed the repo to AtomDive. Live URL: https://jamesking-23.github.io/AtomDive/

### 2026-12-20 - Real screenshots
- **Goal:** Replace mock visuals with real app screenshots.
- **Changes Made:**
  - Added `site/img/*.webp`.
  - `mock(p)` renders a browser frame, plus a phone frame when the project has one.
  - The overlay got a `.ov-live` "Visit …" link.
- **Decisions & Gotchas:**
  - PharmAxis images come from its repo's help images.
  - CV-Certify was run locally with a faked backend, so its verify page shows sample data.
  - StruCal was run on its Next.js dev server with the dev badge hidden.
  - Audit Flow was shot in preview mode with a sample audit.
  - The cloned repos are read-only references; don't commit into them.

### 2026-12-20 - WhatsApp fab number and cache busting
- **Goal:** The floating "Chat with us" button must use 0784 119 867.
- **Changes Made:**
  - Hard-coded the fab href in `core.js`.
  - Added `?v=` version query strings to asset links in `index.html`.
- **Decisions & Gotchas:**
  - The owner still saw the old number: browser and CDN caching of `core.js`.
  - Always bump `?v=` after editing assets.

### 2026-12-20 - Case-study overlay overlap fix
- **Goal:** Tapping "View project" briefly showed overlay content on top of the page.
- **Changes Made:** In `core.js` `open()`:
  - Set the content to `opacity: 0`.
  - The background clip-path wipe runs over 1.05s with expo.inOut.
  - Content is revealed by `delayedCall(0.8)`, then `animIn()`.
- **Decisions & Gotchas:**
  - Verified with frames at 250, 500, 750, 1000 and 1600ms.
  - Commit c1d055d; Pages deploy succeeded.

### 2026-12-20 - 10 brand poster samples
- **Goal:** "Design a poster for this business, 10 samples to choose from."
- **Changes Made:**
  - Created a Design canvas artifact (https://claude.ai/artifact/NDLnSmd1vfMe5H6VZPBnKx) with 10 posters at 794×1123:
    - 01 Sunrise, 02 Terminal, 03 Big type, 04 The work (real screenshots), 05 From idea to launch.
    - 06 Swiss grid, 07 In your pocket (PharmAxis phone), 08 Let's talk (dusk), 09 Orbit, 10 Obsessive detail.
  - Every poster has the logo, Kampala, Uganda and both numbers.
- **Decisions & Gotchas:**
  - No invented statistics.
  - The poster sources live only in the artifact.
  - Fits were first checked by calculation; later batches were rendered locally with Playwright to check overflow.

### 2026-12-21 - Year-end advert posters
- **Goal:** Aggressive, high-hook adverts to close a client before year end. Gist: "Start the new year with a personal portfolio… Call or WhatsApp". 5 samples.
- **Changes Made:**
  - Added a second canvas row "Year-end adverts — portfolio offer" with A1–A5: `Promo2027`, `PromoGoogle`, `PromoLink`, `PromoNew`, `PromoInvisible` (`.dc.html`).
  - Updated `canvas.json`.
  - Fixed stars overlapping text on A4, filled A5's empty middle with a checklist, and enlarged the phone numbers.
- **Decisions & Gotchas:**
  - The owner had edited the canvas from its page (`canvas.json`, BigType). Publishes conflicted, so the live files were read and merged, not overwritten.
  - Deadlines like "Book before 31 Dec" are flagged for the owner to confirm.

### 2026-12-21 - Advert A4 discount and poster 03 headline
- **Goal:**
  - A4: replace "built in Kampala. Book your slot before 31 December" with "50% new year discounts".
  - Poster 03: change "WE BUILD APPS" to "WE BUILD WEBSITES".
- **Changes Made:**
  - A4 now reads "Personal portfolios and business websites. **50% new year discounts.**"
  - Poster 03 headline now reads "We build websites." at 186px with font-stretch 62% so "WEBSITES." fits within the 742px margin.
- **Decisions & Gotchas:**
  - The live BigType file wrote `&amp;` in the font URL from the page. The server refused a publish that changed it back, so keep the live form.

### 2026-12-22 - AI-agnostic handoff system
- **Goal:** Let any AI assistant pick up the project without chat history.
- **Changes Made:**
  - Created `PROJECT_HANDOFF.md` (this file), backfilled from the whole conversation.
  - Created `CLAUDE.md` with standing rules to keep it updated.
- **Decisions & Gotchas:** No secrets are recorded. The posters are referenced by artifact URL, since their files aren't in git.

### 2026-12-22 - TikTok posters
- **Goal:** Poster designs for posting on TikTok.
- **Changes Made:**
  - Added a third canvas row "TikTok" with 5 boards at 1080×1920: `TikPOV`, `TikHalf`, `TikCV`, `TikSigns`, `TikWork` (`.dc.html`).
  - Updated `canvas.json` (boards at y 4309, note "tiktok" at y 4109).
- **Decisions & Gotchas:**
  - Content is kept clear of TikTok's overlay zones: the right-side buttons, the bottom caption and the top bar. The bottom ~420px holds only background art.
  - Every poster uses the owner's 50% new year offer.
  - Renders were checked locally with Playwright. Artifact `/_blob/` images don't load locally, so `site/img/*.webp` was swapped in to check the crops.
  - "Sarah" on T3 is an illustrative name, not a real person.

### 2026-12-22 - TikTok posters: fill the full height
- **Goal:** The owner said the empty bottom space pushed the content up and made it hard to see.
- **Changes Made:**
  - Rebuilt all 5 TikTok posters from the generator script (scratchpad `gen/tik.py`, not in the repo). Each is a flex column with space-between, from y 130 to y 1800.
  - Bigger type: headlines 130–200px, the 50% at 520px, phone numbers at 84px.
  - On T2, lowered the hills and sun so they don't cut into the text.
- **Decisions & Gotchas:**
  - Don't reserve TikTok's bottom caption zone on these posters; the owner prefers big, full-frame content.
  - The live artifact had a page-side save (1797903216) between publishes, and the server applied this update on top of it.

### 2026-12-22 - First lead and proposed pricing
- **Goal:** A lead came in on WhatsApp from the Instagram advert (poster 03, "We build websites"). The owner had no prices.
- **Changes Made:**
  - Researched Kampala market rates.
  - Proposed a package price list and client-handling steps: qualify the lead, send an offer, take a deposit, agree scope in writing, follow up.
  - Recorded the proposal in Section 1 under Pricing.
- **Decisions & Gotchas:**
  - The 50% offer must discount a believable normal price; the discounted price should still pay properly.
  - Domain costs are passed on to the client.
  - Don't record client names or phone numbers in this repo.

### 2026-12-22 - Sales posters: packages, December discount, projects
- **Goal:** The owner set the prices and asked for 4 package posters, 4 December discount posters with device mockups, and 4 sample-client posters. They used a competitor's TikTok posts as an information reference only; don't copy their graphics.
- **Changes Made:**
  - Added 12 boards (1080×1350) in three canvas rows, starting at y 6629.
  - Uploaded the `strucal-m.webp` blob (`/_blob/2fbea37fbbe170874c9e0d69d6c2de98`).
  - Laptop and phone mockups are CSS frames around the real screenshots.
- **Decisions & Gotchas:**
  - No AtomDive URL on the posters (no official domain yet); contacts only.
  - The client posters show the owner's own projects as "Project delivered", not as paying-client testimonials.
  - Laptop height ≈ width × 0.6 + 86px. Size the device container from that, or the laptop covers the text under it.

### 2026-12-22 - Sales posters v2: 3D renders and art direction
- **Goal:** The owner rejected v1 as "AI sloppy", with flat, badly placed devices. They want state-of-the-art posters that make people want the service.
- **Changes Made:**
  - Built a headless three.js studio (scratchpad `r3d/scene.html` + `render.js`, Playwright with SwiftShader). It has a procedural laptop and phone: extruded bevelled metal in silver, space grey or gold, a real keyboard texture, glass bezels, the screenshots as emissive screens, ACES tone mapping, RoomEnvironment reflections and soft VSM shadows. It renders transparent PNGs, then trims them to WebP.
  - Rendered 11 hero shots and uploaded them as canvas blobs (R_hero, R_fan, R_low, R_gold, R_menu, R_phone, R_line, C_pharm, C_cv, C_stru, C_audit).
  - Rewrote all 12 posters with the same names, so the canvas layout is unchanged:
    - Dec: Half price / Full craft; giant 50% with three floating phones; Start 2027 already online; The gift your business deserves (gold devices).
    - Pk: Three ways to go online; The Website Menu (restaurant-menu style); Half price / Same obsessive detail; Pick your website (glass cards).
    - Proj: a case study per product, each with its own colour world.
- **Decisions & Gotchas:**
  - The type system pairs Archivo condensed black with Instrument Serif italic. Add grain via an SVG feTurbulence overlay.
  - Keep device renders as alpha WebP and add CSS radial floor shadows under floating devices.
  - Long prices ("1,000,000") need ≤66px in a 3-column grid at 952px width.

### 2026-12-22 - Sales posters v3: Blender renders and sample websites
- **Goal:** The owner said not to use their own projects on the screens (sample sites are fine) and asked for world-class renders. They had connected Blender MCP on their computer, but this cloud session can't reach it, and the owner approved working in Blender here instead.
- **Changes Made:**
  - Designed 5 fictional sample sites (desktop and mobile) in `marketing/posters/sites/`.
  - Installed Blender 5.3 as the `bpy` wheel from PyPI, in a scratchpad venv. Built `blender/studio.py`, which models:
    - Bevelled aluminium in silver, space, gold and midnight finishes.
    - Individual keycaps, a trackpad, glass bezels and emissive screens.
    - A phone with a camera island and buttons.
    - Lighting from a gradient studio-dome world plus key, rim, top and fill softboxes, shown with Khronos PBR Neutral tone mapping.
    - A shadow catcher with a transparent film.
  - Rendered 11 shots at 1600×1200 with 64 samples and OIDN denoising, about 1–2 minutes each on 4 CPU cores. Uploaded them as canvas blobs, with ids in `gen/blobs3d.json`.
  - Rewrote all 12 posters, renamed the boards and changed the C row title to "Websites by industry".
- **Decisions & Gotchas:**
  - Screen material: black base, emission = screenshot, low specular (0.18), no coat. A strong coat washes out the screens.
  - Metal looked like plastic or a mirror until the world was given a bright-top/dark-bottom gradient. Silver uses roughness 0.44.
  - Clear the `_mcache` material cache on each scene reset, or Blender raises "StructRNA has been removed".
  - Feather the edges of crops of shadow-catcher renders; a hard crop cuts the soft shadow.
  - CSS fake floor shadows were removed wherever the render has real shadows.

### 2026-12-22 - Square package and discount posters
- **Goal:** The owner sent two of a competitor's square posters (a 3-tier package card and a "May special discount" with desktop, tablet and phone) and asked for samples like them. Only the format and information are used; the design is our own.
- **Changes Made:**
  - Added `monitor()` (16:10 panel, chin, foot and arm), `tablet()` and `keyboard()` to `blender/studio.py`.
  - Added tablet screenshots (`*-t.png`, 1440×1006 @1.2).
  - Rendered the X1–X4 desktop scenes (`shotsX.json`) at about 90 s each.
  - Added 8 square boards in two new canvas rows: the package row at y 11929 and the discount row at y 13459. Blob ids are in `gen/blobsX.json`.
- **Decisions & Gotchas:**
  - No email or website on the posters: the owner has no domain yet, and their personal email must never be used.
  - Contacts are the two WhatsApp numbers plus "Kampala, Uganda".
  - The "Online Shop" tier lists only features we can deliver (WhatsApp orders); no payment integration is promised.

### 2026-12-22 - Style rule: no script/italic serif, light backgrounds
- **Goal:** Owner feedback: curly italic serif fonts "are associated a lot with Claude", and dark backgrounds look AI-made. Wants more light posters.
- **Changes Made:**
  - In `gen/art.py`, `defont()` converts every Instrument Serif italic to upright Archivo (600/700, about 0.74× size) and drops the font link; `write()` and `sq.py`'s `writeQ()` both call it.
  - A "LIGHT OVERRIDES" block in art.py redefines d1, d3, d4, p1, p4 and case() to use light paper, sky or tinted backgrounds. The sq.py overrides redefine q2, q4 and discounts() the same way.
  - Sample sites: Fraunces, Cormorant and Playfair were swapped for Bricolage Grotesque, Manrope and DM Sans, and all text is upright (`*{font-style:normal!important}`). The screens were re-shot and all 15 Blender scenes re-rendered (new blob ids in blobs3d.json and blobsX.json).
- **Decisions & Gotchas:**
  - **Standing style rule:** no script or italic serif fonts anywhere, and prefer light backgrounds. Dark is allowed only for small accents such as cards and footer bands.
  - Sizes in `defont` are derived from the serif sizes, so check line wraps after changing them.

### 2026-12-23 - 3-slide website carousel
- **Goal:** A scroll-stopping 3-slide carousel (1080×1350) selling Atom Dive websites.
- **Changes Made:**
  - `gen/car.py` builds one 3240×1350 panorama and cuts it into 3 boards (CarHook, CarTurn, CarOffer). The C2 salon laptop render crosses the 1|2 seam and a yellow sun crosses the 2|3 seam, so swiping feels continuous.
  - Story arc: (1) "Your customers are Googling you" with a search card where the fictional Lumière salon beats an "INVISIBLE" business; (2) "They booked the one with a website" with 4 benefits; (3) "Half price. This month." with 3 tiers and a WhatsApp CTA ("Send WEBSITE").
  - The canvas gets a new row: note at y 14789, boards edge to edge at y 14989. PNG exports are in `marketing/posters/carousel/`.
- **Decisions & Gotchas:**
  - The search card is generic (no Google logo or branding).
  - Slide 3 promises "See your design before you pay" (from the trust advice) and "Free domain & hosting, year one". The owner should confirm both before posting.
  - The checker's EDGE flags on Car* are expected: the other slides' content sits off-board in the panorama.

### 2026-12-23 - Carousel B: "How it works" (4 slides)
- **Goal:** The owner loved the seamless carousel concept and asked for another.
- **Changes Made:**
  - `gen/car2.py` builds a 4320×1350 panorama cut into 4 slides (Car2Hook, Car2Tell, Car2Build, Car2Live) on a pale sky background.
  - What ties the slides together:
    - a dotted timeline with numbered nodes 01–04 runs along the bottom of all slides and ends at a red "LIVE" tag;
    - the X1 desktop scene crosses the 1|2 seam, the yellow sun crosses 2|3, and the D1 laptop crosses 3|4.
  - Slide content:
    1. Hook "One message. A website that sells." with a WhatsApp chat mock for a fictional bakery.
    2. Steps 01 Send "WEBSITE" and 02 See it first.
    3. Step 03 with a "Your website 80%" build-progress card.
    4. Step 04, the price card (700k → 350k) and the WhatsApp CTA.
  - Canvas row: note at y 16589, boards at y 16789. PNGs are in `marketing/posters/carousel/`.
- **Decisions & Gotchas:**
  - car2.py execs car.py's helpers (everything before `P = ''`) and adds the blobsX ids to `A`.
  - `gen/chkCar.sh` is now set up for Car2. Change its glob and file list to re-check carousel A.
  - Step 02 again promises a preview before payment; the owner should confirm.

### 2026-12-23 - Client sample poster (bakery)
- **Goal:** A "WANT SUCH A WEBSITE?" poster showing a sample landing page made for a prospective bakery client, on a laptop with a phone beside it.
- **Changes Made:**
  - Built a sample bakery landing page (desktop + mobile) with an SVG drip-cake hero, rendered it as a Blender laptop + phone scene (C2 camera, gold phone), and added a 1080×1350 poster as a new "Client samples" canvas row (note y 18389, board y 18589).
- **Decisions & Gotchas:**
  - Per the privacy rule, the client name and its files are kept out of the repo. Source is only in the session scratchpad (sites/conrad*.html, gen/cc.py) and the canvas.
  - The poster shows Atom Dive's logo and contacts only. The sample site has no real phone number, address or reviews for the client.

### 2026-12-23 - "Your website stays awake" photo poster
- **Goal:** A poster built on an owner-supplied photo (a laptop glowing in a dark room) with the top line "websites stay awake so you sleep well" and the bottom line "get yours today".
- **Changes Made:**
  - `gen/awake.py` crops the photo to 1080×1200 and places it at y 150 on black so the laptop clears the headline.
  - Text, top to bottom:
    - "YOUR WEBSITE STAYS AWAKE.", then "So you can sleep well." with a sky-to-orange gradient that matches the screen glow;
    - "GET YOURS TODAY." with contacts and "from UGX 350,000".
  - Added as board K2 on the client-samples row (x 1160, y 18589). PNG is at `marketing/posters/carousel/Awake.png`.
- **Decisions & Gotchas:**
  - Dark background on purpose, because the owner supplied the photo; the light-background preference doesn't apply.
  - The small line claims only what a website does ("showing your prices and taking orders at 2 a.m."), not answering customers.

### 2026-12-24 - TikTok engagement carousels (5 sets × 3 slides)
- **Goal:** Comment-bait photo posts worth paying TikTok Promote for.
- **Changes Made:** `gen/tt.py` (+ `gen/wrapT.sh` for 1080×1920) builds 5 seamless 3-slide sets; PNGs in `marketing/posters/tiktok/`. Canvas rows from y 20189.
  - A `TkHot` hot take: "No website? Then it's a hobby, not a business." → reasons → comment AGREE/DISAGREE.
  - B `TkAB` WhatsApp status vs website → "Comment A or B".
  - C `TkPrice` guess the price → blurred hint → reveal UGX 600,000.
  - D `TkRate` rate 3 sample sites 1–10 → "comment your 3 scores", 1–10 scale runs across all slides.
  - E `TkTag` "Tag a business that still says DM for price" → 5 turn-offs → tag 3 owners.
- **Decisions & Gotchas:** Each set asks for a one-word/number reply (low effort = more comments). Text kept above y≈1500 and left of x≈920 so TikTok's caption and side buttons don't cover it. Provocation aimed at habits, never at named businesses or people.

### 2026-12-24 - Client-site explainer video (personal portfolio sample)
- **Goal:** A 30s narrated vertical video (no subtitles) walking through a sample portfolio site for a fashion stylist while promoting Atom Dive.
- **Changes Made:** Built in the scratchpad only (the subject's photo and name stay out of the repo).
  - Voice: Kokoro TTS (kokoro-onnx, model files from the GitHub releases), voice `af_heart`, speed 1.05. Each line is generated separately, so the video can be timed to it. Names are respelled phonetically for the voice only.
  - Video: deterministic HTML with `R(t)`. Frames are stepped with Playwright with adaptive sub-frames for motion blur, then averaged and encoded with ffmpeg (1080×1920, 30fps, crf17).
  - Motion: masked line reveals, photo wipe, count-up stats, staggered gallery and row reveals, curved cursor paths, click ripples, a WhatsApp chat pop-up that types and sends, a section rail, and a yellow wipe into the end card.
  - Audio: voice, synthesized clicks and typing, and a very quiet pad.
- **Decisions & Gotchas:**
  - The owner rejected "AI-looking" design: no Inter, Bricolage, DM Sans, Space Grotesk, Manrope or tracked-mono labels, and no cream + terracotta, sage or purple gradients.
  - The client site uses extended Archivo + Schibsted Grotesk, white/black + cobalt #1d3bff, and sharp corners.
  - When injecting a site into a video page, watch for class-name clashes (`.k` and `.in` broke the layout).

### 2026-12-25 - Explainer video re-cut to the owner's own voiceover
- **Goal:** Replace the computer voice with the owner's recording (cleaned in Adobe Podcast) and re-time the video to it, using a simpler script.
- **Changes Made:**
  - Word timings come from offline speech-to-text: sherpa-onnx with the Parakeet TDT 0.6B int8 model, from the k2-fsa GitHub releases. Every animation is keyed to the spoken word.
  - New intro: a terminal-style typed "~/atomdive" logo, then a kinetic headline ("We make websites for shops/hotels/schools & people").
  - New end card: "Discount", with UGX 700,000 struck out and 350,000 slamming in; the phone-number groups appear as they're spoken.
  - Final cut: 34s, 1080×1920. Kept in the scratchpad only.
- **Decisions & Gotchas:**
  - Voice notes come as .opus: convert them to WAV/MP3 with ffmpeg, because renaming the extension isn't enough.
  - DeepFilterNet 0.5.6 needs a stub for `torchaudio.backend.common`, and its model zip has to be fetched from raw.githubusercontent.com.
  - The owner now prefers cleaning voice in Adobe Podcast themselves.

### 2026-12-25 - Merry Christmas post
- **Goal:** Holiday greeting post in the Atom Dive style.
- **Changes Made:**
  - `gen/xmas.py`: a Christmas tree built from 15 green "browser window" cards in rows of 1–5, with red and yellow baubles, yellow glowing lights, a yellow star and a laptop base as the trunk.
  - "MERRY CHRISTMAS." headline, a thank-you line, and a footer with "& a big 2027." and the number.
  - 1080×1350 on a light #f3f2ee background. Canvas row "Holiday" at y 32040. PNG at `marketing/posters/carousel/Xmas.png`.
- **Decisions & Gotchas:** Labels use Archivo instead of mono, following the no-AI-fonts rule. Snow is kept out of the text areas.

### 2026-12-27 - "5 days to 2027" seasonal poster
- **Goal:** A topical poster for 27 Dec: start the new year with your business online.
- **Changes Made:**
  - `gen/today.py`: "5 DAYS TO 2027." headline plus a tear-off calendar showing 1 January, and a line about starting 2027 online.
  - A new Blender render (`bl3d/shotsAP.json`, space-grey laptop) of the redesigned portfolio sample, uploaded as a blob.
  - Four black "what you get" chips (works on every phone, WhatsApp button, Google Maps, prices online).
  - Discount line: 700,000 struck out, 350,000 shown. Contacts.
  - Canvas board at x 1160, y 32240. The PNG isn't committed because it shows the portfolio subject's photo.
- **Decisions & Gotchas:**
  - Applies the inspiration lessons (real-looking prop, what-you-get chips, few big words) without copying.
  - Blender renders need the feather mask (inset 40, blur 20), or the shadow plane shows a hard box edge.


### 2026-12-27 - 3 new-year sample posts
- **Goal:** Three more new-year posters, with no client or sample photos.
- **Changes Made:** `gen/ny.py`, PNGs in `marketing/posters/newyear/`.
  - NYGoals: yellow sticky note of "2027 goals". Three are ticked; "Get a website" is unticked, with a cursor about to click it.
  - NYSearch: a phone showing a "salon near me" search. The competitors listed are fictional; one dashed slot reads "Your business?".
  - NYReceipt: a receipt listing what's included, with a new-year discount bringing the total to UGX 350,000, plus a "50% off" stamp.
  - Canvas boards at y 32240, x 2340, 3520 and 4700.
- **Decisions & Gotchas:** Each post centres on one real-world object (sticky note, phone, receipt) rather than a laptop mockup. Archivo's narrowest width is 62, so long headlines need a smaller size, not more condensing.
