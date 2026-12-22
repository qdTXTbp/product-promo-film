# Product Promo Film · 软件宣传片导演

An Agent Skill for producing polished, original and verifiable software launch trailers, product demos, motion graphics and music-synced PVs.

面向 Codex 和兼容 Agent Skills 的工具，让 AI 从导演、美术、分镜、音乐、动效、真实产品录屏一直做到可编辑项目、成片与质量验收。它学习公开作品的方法，不复制具体作品，也不是模型权重蒸馏。

## Features / 核心能力

- Creative direction: original hook, one visual motif, story and proof, brand-driven art direction.
- Motion design: styleframes, beat maps, semantic transitions, typography and camera choreography.
- Real product truth: versioned evidence, genuine UI, scientific or technical accuracy, labelled prototypes.
- Production: deterministic frame rendering, editable source, local-first asset handling, Remotion, HyperFrames, Blender or FFmpeg as appropriate.
- Verification: a 100-point quality rubric, timecoded critique, timeline and media checker, and test cases.
- Example treatments: a MIDI/music tool, a scientific data-analysis toolkit, and a research PDF translation app.

## Installation / 安装

1. Download or clone this repository.
2. Copy the entire skill directory (containing SKILL.md, references/, assets/, scripts/) into your agent's user or project skill directory. For Codex user scope, use `$CODEX_HOME/skills/product-promo-film` or `~/.codex/skills/product-promo-film` when CODEX_HOME is unset; for project scope use the supported project skills directory (e.g. `.agents/skills/product-promo-film`). Keep the folder name `product-promo-film`. Consult the [Codex Skills guide](https://developers.openai.com/codex/skills).
3. Refresh or restart the client if needed, then invoke `$product-promo-film` using Codex or the equivalent skill selector.

## Example invocation / 示例提示词

```text
使用 $product-promo-film 制作 45 秒软件宣传片。
核实当前发布版本与真实功能，设计两个不同创意并选优；
以真实 UI 为证据，原创音乐或授权配乐，完成分镜、风格帧、
可编辑源工程、成片和质量报告。不要改动产品本体或自动发布。
```

English: Use $product-promo-film to make a 45-second product trailer. Verify the current release, compare two creative directions, prove features with actual product footage, and deliver an editable project, MP4 and evidence-based QA.

Planning-only requests may stop at the brief, storyboard, or styleframes. No models, frameworks, accounts or paid services are installed by this skill automatically. To render an actual film, use available local tools and properly licensed source assets.

## Repository

- `SKILL.md` — Skill entrypoint.
- `references/case-studies.md` — public Opus creator workflows, source projects and professional product design methods, with citations and limitations.
- `references/render-qa.md` — directing, editing, sound, deterministic rendering, quality gates.
- `references/project-treatments.md` — genre-specific examples.
- `assets/storyboard-template.md`, `assets/sample-manifest.json` — reproducible project materials.
- `scripts/check_promo.py` — timeline and media checks.
- `scripts/test_check_promo.py` — independent mechanical contract tests.

## Validation / 验证

```bash
python -B scripts/test_check_promo.py
python -B scripts/check_promo.py assets/sample-manifest.json
python -B scripts/check_promo.py path/to/manifest.json --media path/to/output.mp4 --decode
```

The checker uses only Python's standard library for manifest checks; FFmpeg and FFprobe are required for media/decode checks. A green mechanical check does not verify visual quality, scientific accuracy, rights, audible mix or claims. The example manifest is illustrative, not a real product claim.

The documented tests cover valid timelines, invalid gaps/overlaps/ranges, missing/unknown/unverified claims, prototype labels, odd dimensions and incomplete endings. A generated 15-second H.264/AAC sample passed media/decode checks; a one-second silent 320×180, 24-fps mismatched sample was rejected. No external footage is redistributed.

## Sources and scope

See the linked case studies for creator reports and design-team publications. The archived research is based on published production breakdowns, code/storyboards and descriptions of video evaluations; some external full videos were not accessible for complete independent playback. Do not use this document as a claim that Opus internals were reconstructed or as evidence that any final video has been reviewed. The skill establishes practical methods to inspect references and validate the actual new film.

Third-party examples, trademarks and linked works remain their respective owners' property; no third-party images, clips, music or source code are bundled. The repository author should select a license before publicly licensing this skill.

