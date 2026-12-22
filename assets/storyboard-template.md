# Production template (copy into a local video project)

## brief.md
- Product, build/tag, source path, actual feature evidence (release notes + captured test)
- Audience / pain point / one-line promise / desired emotion
- Platform, language, format, fps, runtime, offline policy
- Creative concept A and alternative B; why chosen
- Art system: palette, fonts/licensing, grid, subject/motif, camera grammar, light/material, UI proof style, transitions and banned motifs
- Verified claims (claim ID, exact words, evidence path, status shipped/prototype and labels)
- Rights/private assets (permission, provenance, restrictions; no automatic upload)
- Success: at ≤4s attention, at ≤12s understands tool, proof, CTA, review gates

## beat-map.csv
time_ms,frame,label,strength,source,notes
0,0,opening,soft,original MIDI or authorized audio,verify actual onset
(replace sample row with true markers)

## Shot table (copy; examples only, do not substitute unverified facts)
| ID | start/end frame [exclusive] | dramatic purpose | main focal object and exact action | source/claim ID | camera+layout | keyframes/ease/hold | music/SFX/voice | cut continuity | risk/verification |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 0–90 | hook | one product motif evolves | original | close up | 0–40 move; 40–90 hold | beat A | object matches S02 | mobile readable |
| S02 | 90–360 | evidence | show authentic import→result | C01 | expand to exact UI crop | click on marker; result hold | music phrase B | same motif | real source |
| S03 | 360–450 | CTA | product logo / current version / actual link | C02 | fixed | 2+ s hold if needed; adjust duration | resolve | echo opening | correct branding |

## asset-register.csv
asset_id,path_or_url,source,license_or_permission,used_in,private_or_public,modifications,notes
Only add assets you may use. No third-party clip/audio copies without rights; release proof use your tool's real UI.

## review.md
Revision, render fps/size/duration, link or local path
Time/frame, P0/P1/P2, observation, proposed fix, retest result
Rubric scores (with evidence), P0 status, playback/audio limits, output ffprobe/decoding receipts
Actual source/build and reproducibility instructions; approved final output path

