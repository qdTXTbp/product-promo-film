# Reference study: lessons, evidence and limits
Assembled 2026-12-22. This is a distillation of publicly documented work, not weight-level model distillation. No footage, code, music or prompts are copied into this skill. The source evidence here consists of creator posts, public source code/storyboards, documented benchmark examples and product-team breakdowns. Where streaming playback was not available, do not describe the notes as personally watched or audio-verified. When producing a real film, open the reference if possible and repeat the frame/audio study.

## Opus works and methods

### A. Grip 24-second trailer (Opus 5.5, creator Szymeo)
[Creator's production breakdown](https://www.reddit.com/r/claude/comments/1y0c8h8/i_asked_claude_code_opus_55_to_make_a_24_s_launch/). **Evidence: creator's post with clip, timing and process; not independent full decoded playback.** It organizes features over music phrases and aligns real on-screen action with musical beats. Uses actual screen captures, controlled depth/lighting, an impact moment for the logo, two review passes. 
**Distill:** build a beat map from the real audio first; place high-information actions and logo on musical accents and let feature result hold. Screen UI can be a spatial plane for transitions but restore frontal readable view. Use a contact sheet to catch crops and weak closing; do not rely solely on stills. Avoid adopting the reported extreme rendering or token budget as a default.
**Adaptation:** a MIDI tool can use its real note events and tempo map: animate an original phrase with visible consequences, cut on actual accents, and show precise editing results; never fake timing or latency.

### B. 24-second seamless miniature film (Opus 5.6, EconomistOk2763)
[Creator's write-up](https://www.reddit.com/r/claude/comments/1yqmxye/i_asked_opus_56_for_a_short_film_it_wrote_one_in/). **Evidence: creator account, not verified rendering or model attribution beyond author.** Reports a procedural scene and deterministic frame time, coherent opening/closing seed image, synthesized score with external narration, high sample cost, white frames due to graphics context loss and need for final audio listening.
**Distill:** one object has a visible emotional journey; match its motion across transitions, repeat opening motif in the payoff. Use cheap tests before costly renders. Avoid relying on live elapsed time; check GPU failures and black/white frames; use render segment recovery. A gentle ending can resolve a musical phrase/visual arc without requiring every film to loop.

### C. Hovercast Events launch trailer (Claude, creator with video background)
[Creator's workflow](https://www.reddit.com/r/ClaudeAI/comments/1wvw1il/ive_worked_in_video_for_20_years_claude_made_us_a/). **Evidence: creator reports code-authored animation, synthesized soundtrack, authentic event clips, multiple rounds and playback problems caught by creator. Model version not established by this post.**
**Distill:** combine real evidence and designed staging, prepare an editable project, listen to music without the visuals, and review motion at real speed. A full programmatic render does not prove taste. Give precise critique (e.g., “stop camera at 17.2 s; allow result 1.1 s; remove competing glow”), not vague “better.”

### D. PDoomVideo, reproducible Opus 5.5 project
[Creator repo](https://github.com/JohnHeibel/PDoomVideo), [animation guide](https://github.com/JohnHeibel/PDoomVideo/blob/main/ANIMATION_GUIDE.md), [storyboard](https://github.com/JohnHeibel/PDoomVideo/blob/main/STORYBOARD.md). **Evidence: published project structure, authored guide and render instructions; not reenacted here.** The second version is split into chapters; shared style, timing, character and camera functions; each shot paints a full frame from a deterministic time. 
**Distill:** write a visual contract before working on shots; isolate shot modules, share palette/camera/timing, and use a frame-based render with resumable chunks. Give motifs and cast a stable identity throughout. Align actions to landmarks in soundtrack rather than making unrelated equal-length scenes. Avoid copying that character, song, storyboard or art; public availability is not a license.

## Professional/benchmark examples worth learning from

### E. Figma Brand Studio, 3D transforms product launch
[Direct post by motion design director](https://www.figma.com/blog/how-3d-transforms-and-figmas-agent-brought-a-launch-video-to-life/), [team process video](https://www.youtube.com/watch?v=3WvRF5yn47k). **Evidence: official design-team breakdown with described motion/stills.** The strongest takeaway is that the new capability is used as the material of the film: typographic structures and cards gain spatial relationships that only movement reveals. They prototype reusable components, test compositions and iterate color in context.
**Distill:** represent the product's genuine operation through the opening's visual metaphor, build reusable assets to ensure coherence, then reveal the actual interface. Change one visual variable at a time. For a crystal analysis tool: move from a crystal lattice through a real indexed view to an accessible scientific result; don't use unrelated generic particles.

### F. HeyGen Code2Video Benchmark: strong and weak hook / feature / CTA
[Original research article](https://www.heygen.com/research/introducing-code2video-benchmark), [Artificial Analysis evaluation and examples](https://artificialanalysis.ai/articles/code2video-aa). **Evidence: documented reference briefs and evaluator comparisons, not a personal playback score.** Their strong Figma-style hook travels from a small visual detail to card, web page, and editor; movement decelerates into a stationary workspace where function can be read. Negative examples show texts colliding, scale too small, wrong spacing, drifting caret, clipped payoff, and movements that render but don't communicate. AA's Oct 2026 benchmark favored Opus 5.5 among then-tested models; [Intelligence's Code to Video](https://intelligence.ai/leaderboard/code/code-to-video) has more recent GPT-6.3 results but is not an Opus 5.6 comparison. Rankings are not guarantees.
**Distill:** detail→context→tool→proof is a good camera grammar when relevant. Keep a single focal point, deliberate scale, and full final hold. Compare the actual output against the brief: content fidelity, motion, composition, typography, polish and completeness. Use human blind review when possible; do not equate an LLM's self-critique to a verdict.

### G. Raycast Focus and Linear launch storytelling
[Raycast product launch page / video](https://www.raycast.com/core-features/focus), [Linear product launch narrative](https://linear.app/next), [Linear design refresh](https://linear.app/now/behind-the-latest-design-refresh). **Evidence: official product communication and visual design rationale; not a shot-by-shot film review.** Raycast communicates a single problem, then concrete control and result; Linear articulates a changed workflow rather than presenting a list of controls. 
**Distill:** hit one clear audience pain point, then show a simple actual action producing a visible benefit. Restrained graphic tone and screen hierarchy are usually more effective for scientific and utility products than incessant decoration.

## A practical reference intake protocol for future use
1. Verify source and model attribution; never assume the creator's claimed workflow or score is independently verified. Save URLs/access date and scope of review.
2. If reference media may be accessed lawfully, inspect 0/10/25/50/75/90/100% and every shot boundary; use original video/audio only for analysis, not reuse. Identify shot duration, camera, crop, typography, subject movement, accents, musical tempo, proof moments and ending. Compare silent vs sound; inspect at playback speed and slow.
3. Take notes as observation/inference/transfer. Example: observation: one object persists through layers; transfer: an actual note becomes our product's timeline. Never replicate source identity, specific script or choreography.
4. For each adopted principle, write a matching shot, measurable check, and counterexample. Keep references offline notes only; update when actual frame evidence becomes accessible.

