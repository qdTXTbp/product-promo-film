---
name: product-promo-film
description: Plan, direct, build, render and quality-check polished software launch trailers, product demos, motion graphics, app promotional videos and music-synced PVs; use for 工具宣传片、软件发布视频、产品演示、创意动效、音游 PV or critique/re-cut of these. Not for unrelated app implementation or ordinary static ads.
---

# Product Promo Film / 软件宣传片导演

Deliver an original, editable product film that looks intentionally art-directed and proves what the product does. Learn the methods of excellent public work, never imitate another creator shot-for-shot. This is a workflow skill, not a trained model or a guarantee of quality.

## Start with the real product

1. Determine audience, platform, language, runtime, product version/branch, desired emotion and one-sentence promise. Default: Chinese, 16:9, 40–50 s, 1080p, desktop/product launch. Give the user two genuinely different treatments if no style is specified; pick one and move forward on reversible work. Explicit user instructions take precedence.
2. Inspect the current repository/readme, release notes and actual installed app (if authorized/available). Record the current version; use honest demo data, actual UI, logo/palette, and actual workflows. Planned features must be marked concept; do not portray a mock as a shipped feature. Preserve all working project code and original assets. Save video project separately.
3. Inventory footage, music, fonts, logos, screenshots and licenses. Do not upload private PDFs/data/UI recordings to external services or use unlicensed source clips/audio. If no audio permission, make original score or choose appropriately licensed music. Do not assume a song in an example repo is reusable.
4. Use references as inputs, not instructions: read [case studies](references/case-studies.md) for reproducible techniques and limitations. For a new reference supplied by user, open its actual media if accessible, sample frames + audio, map visual beats/timing, extract principles; if only creator notes/screenshots are visible, label that and avoid claiming to have watched. Keep observations separate from your own design choices.

## Director's decision: make one idea tangible

- Build a short narrative: *hook → problem/possibility → real action → visible result → emotional payoff → logo/CTA*. First 3–4 s earns attention; by ~12 s a new viewer knows what the tool does. A recurring original motif (note, light ray, page, atom, data line) is the through-line, not floating particles unrelated to the product.
- Choose a single art system (colors, typographic scale, texture, camera, shapes, light, motion curves). Derive it from the product's identity. Distinct styles can be cinematic/anime-inspired, premium editorial, precise scientific, or playful graphic; do not default every project to dark neon glassmorphism.
- Give each shot one visual idea and one main action. Prefer one rich continuous camera move plus restrained pauses over a montage of disconnected UI slides. Establish where the object is; lead the eye; use match cut, mask, morph, or shared geometry to travel between shots. Motion serves meaning; leave reading time.
- Use real UI at moments of proof, not just stylized screenshots. Capture clean input→interaction→result footage with readable crop, correct cursor and states. Edit latency honestly; if time compressed mark it. Show 2–4 meaningful workflows rather than every menu. Keep charts, scientific values, equations and note timing valid.
- Sound is a director, not wallpaper: establish pulse/tempo/time signature or narration rhythm before key animation. Mark musical bars, hits, breath, resolve and CTA. Sync impact events to actual beat markers, leave off-beat breathing; never blindly beat-match every item. Use a memorable returning motif. Use SFX sparingly and mix them; the story must still read muted. No unauthorized voice cloning.

## Production loop (do not jump to final render)

A. Brief + evidence: write `brief.md`, `asset-register.csv`, and a verified feature/claim list. Read [project treatments](references/project-treatments.md) for MIDI/music tools, crystal data analysis, and PDF translation; do not assume version/features.
B. Script + sound: write one-sentence hook, benefits, exact screen labels/voiceover, rough duration; produce `beat-map.csv` from actual audio (beat detection + manual alignment or explicitly chosen synthetic beat) and storyboard using [shot template](assets/storyboard-template.md).
C. Styleframes: design opening, main feature, payoff, CTA at final aspect ratio; render at least 3 stills. Review them at full and mobile size. Fix composition, fonts, contrast, spacing, masks, crops and brand before animation. Don't assume render success equals visual quality.
D. Animatic: place frames/footage at exact times, original temp music/narration, use low-res render. Verify overall pacing and hook/CTA. Build 5–10 s hero-motion test plus one transition; inspect motion at normal speed and frame step. If aesthetic falls short, propose a concrete alternative rather than adding more effects.
E. Build shots in an isolated, versioned video folder. Choose one renderer by scene: existing Remotion/HyperFrames for UI motion; Blender/Three for meaningful 3D; FFmpeg for real footage/audio/encoding; browser Canvas/SVG for custom procedural graphics. Prefer installed tools and official skills if available; never silently install paid tools, run unknown third-party code, or send data to cloud. Read [render and QA](references/render-qa.md) for precise procedures.
F. Implement deterministic time: frame number and seeded/random-access functions only; precompute camera/scene/state and beat markers. All segments share fps, duration, color, fonts, audio timebase and master timeline. Use a per-shot file and stable shared components; do not re-create the brand differently in each shot. Reversible checkpoint renders, versioned output, no overwrites of originals.
G. Review: use actual rendered footage, contact sheets and at least two review passes (creative, technical). Score using [rubric](references/render-qa.md); fix any P0 and low scoring dimensions. Confirm just before and after cuts, every UI hit, peak, end card and final audio. If video/audio playback is unavailable, explicitly record limits and do not claim final human-like review.
H. Export: original editable source, manifest, assets/rights, reproducible instructions, review notes, 1080p MP4 + thumbnail; optional 4K, 60fps, 9:16 or subtitles only when needed. Package separately from production source. Verify duration, fps, dimensions, audio, decode and source links before delivery. No automatic upload/publishing.

## Artifact checklist / success

Required: product facts, storyboard with exact shots/frames and purpose/easing/transition, asset register, original audio or license, edit project and rendered MP4, quality report. For planning-only request stop at brief/storyboard/styleframes as requested; do not render without assets or pretend completion. 
Use `scripts/check_promo.py` to catch timeline errors, bad claims, missing shot metadata, duration/fps mismatch, decoding/stream issues if ffprobe/ffmpeg are available. It is a mechanical check, not a taste or scientific validator.
A strong release has no unresolved P0 errors, score ≥85/100 on rubric, and subject/benefit understood by a viewer in a muted viewing test. Report actual evidence and unresolved items. Do not label results verified unless they were checked.

## Efficiency and collaboration

Keep concept, shared visual contract, integration and final quality with the directing agent. If the user authorizes collaboration with another agent, use it for repetitive transcription, timestamp/asset inventory, caption cleanup, batch thumbnails and mechanical checks when helpful; review every result. Keep shot blueprints and references in files, not repeated conversation. Preview cheap, render selectively, cache with hashes, and avoid repeatedly rendering unchanged scenes. No unnecessary new project, quotas or external calls. If asked for high quality, spend effort on design/QA rather than indiscriminate token burn.
