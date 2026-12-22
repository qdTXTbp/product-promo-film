#!/usr/bin/env python3
"""Check the mechanical film contract. This cannot judge taste, rights, or scientific truth."""
import argparse
import json
import math
import pathlib
import shutil
import subprocess
import sys
from fractions import Fraction

def is_int(x):
    return type(x) is int

def check_manifest(m):
    errs = []
    if not isinstance(m, dict):
        return ["manifest must be a JSON object"]
    if not isinstance(m.get("title"), str) or not m["title"].strip():
        errs.append("title missing")
    for key in ("fps", "width", "height", "duration_frames"):
        if not is_int(m.get(key)) or m[key] <= 0:
            errs.append(f"{key} must be a positive integer")
    for key in ("width", "height"):
        if is_int(m.get(key)) and m[key] % 2:
            errs.append(f"{key} must be even for default H.264 yuv420p")
    if errs:
        return errs
    claim_map = {}
    claims = m.get("claims")
    if not isinstance(claims, list):
        return errs + ["claims must be an array"]
    for c in claims:
        if not isinstance(c, dict):
            errs.append("claim must be an object")
            continue
        key = c.get("id")
        if not isinstance(key, str) or not key.strip() or key in claim_map:
            errs.append("missing or duplicate claim id")
            continue
        claim_map[key] = c
        if not isinstance(c.get("text"), str) or not c["text"].strip():
            errs.append(f"{key}: claim text missing")
        if c.get("status") not in ("verified", "prototype"):
            errs.append(f"{key}: unverified claim, cannot present as shipped")
        if not isinstance(c.get("evidence"), str) or not c["evidence"].strip():
            errs.append(f"{key}: evidence missing")
        if c.get("status") == "prototype" and not (isinstance(c.get("label"), str) and c["label"].strip()):
            errs.append(f"{key}: prototype must be clearly labelled")
    shots = m.get("shots")
    if not isinstance(shots, list) or not shots:
        return errs + ["shots must be a nonempty array"]
    cursor = 0
    ids = set()
    for s in shots:
        if not isinstance(s, dict):
            errs.append("shot must be an object")
            continue
        sid = s.get("id")
        if not isinstance(sid, str) or not sid.strip() or sid in ids:
            errs.append("missing or duplicate shot id")
        else:
            ids.add(sid)
        label = sid if isinstance(sid, str) else "<shot>"
        a, z = s.get("start"), s.get("end")
        if not is_int(a) or not is_int(z) or not 0 <= a < z <= m["duration_frames"]:
            errs.append(f"{label}: invalid [start,end) frame range")
        else:
            if a != cursor:
                errs.append(f"{label}: gap or overlap: expected {cursor}, got {a}")
            cursor = z
        for field in ("purpose","focus","action","easing","transition","audio"):
            if not isinstance(s.get(field), str) or not s[field].strip():
                errs.append(f"{label}: missing {field}")
        refs = s.get("claims")
        if not isinstance(refs, list):
            errs.append(f"{label}: claims must be array")
        else:
            for ref in refs:
                if not isinstance(ref, str) or ref not in claim_map:
                    errs.append(f"{label}: unknown claim {ref!r}")
    if cursor != m["duration_frames"]:
        errs.append(f"last shot end {cursor}, expected {m['duration_frames']}")
    if isinstance(shots[-1], dict) and shots[-1].get("purpose") == "CTA":
        a,z = shots[-1].get("start"),shots[-1].get("end")
        if is_int(a) and is_int(z) and z-a < 2*m["fps"]:
            errs.append("CTA hold shorter than 2 seconds (extend or document an exception)")
    return errs

def check_media(m, media, decode=False, silent=False):
    errs=[]
    probe=shutil.which("ffprobe")
    if not probe:
        return ["ffprobe unavailable; media not verified"]
    try:
        p=subprocess.run([probe,"-v","error","-show_format","-show_streams","-of","json",str(media)],capture_output=True,text=True,encoding="utf-8",errors="replace",check=True,timeout=30)
        d=json.loads(p.stdout)
    except (subprocess.SubprocessError, ValueError, OSError) as e:
        return [f"ffprobe failed: {e}"]
    v=[s for s in d.get("streams",[]) if s.get("codec_type")=="video" and not s.get("disposition",{}).get("attached_pic")]
    a=[s for s in d.get("streams",[]) if s.get("codec_type")=="audio"]
    if len(v)!=1:
        errs.append(f"expected one video stream, got {len(v)}")
    if not a and not silent:
        errs.append("audio missing (use --silent only for intentionally silent films)")
    if v:
        sv=v[0]
        if (sv.get("width"),sv.get("height"))!=(m["width"],m["height"]):
            errs.append("resolution does not match manifest")
        try:
            fps=Fraction(sv.get("avg_frame_rate", "0/1"))
            if abs(float(fps)-m["fps"])>0.01:
                errs.append(f"fps mismatch: {fps}")
        except (ValueError,ZeroDivisionError,TypeError):
            errs.append("frame rate unknown")
        try:
            n=int(sv["nb_frames"])
            if n!=m["duration_frames"]:
                errs.append(f"video frames {n}, expected {m['duration_frames']}")
        except (KeyError,TypeError,ValueError):
            print("NOTE: exact frame count not present in metadata; decode/count separately")
        want=m["duration_frames"]/m["fps"]
        try:
            runtime=float(sv.get("duration") or d.get("format",{}).get("duration"))
            if not math.isfinite(runtime) or abs(runtime-want)>max(0.05,1.5/m["fps"]):
                errs.append(f"video duration {runtime} differs from expected {want:.3f}s")
        except (ValueError,TypeError):
            errs.append("video duration unknown")
        for sa in a:
            try:
                aud=float(sa["duration"])
                if not math.isfinite(aud) or abs(aud-want)>0.15:
                    errs.append(f"audio duration {aud} differs from video {want:.3f}s; inspect intentional tails")
            except (KeyError,ValueError,TypeError):
                print("NOTE: audio duration not available; inspect sync separately")
    if decode:
        ff=shutil.which("ffmpeg")
        if not ff:
            errs.append("ffmpeg unavailable; full decode not verified")
        else:
            try:
                subprocess.run([ff,"-nostdin","-v","error","-xerror","-i",str(media),"-map","0:v","-map","0:a?","-f","null","-"],check=True,timeout=600)
            except (subprocess.SubprocessError,OSError) as e:
                errs.append(f"full decode failure: {e}")
    return errs

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest",type=pathlib.Path)
    ap.add_argument("--media",type=pathlib.Path)
    ap.add_argument("--decode",action="store_true")
    ap.add_argument("--silent",action="store_true")
    args=ap.parse_args()
    if args.decode and not args.media:
        ap.error("--decode requires --media")
    try:
        m=json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    except (OSError,ValueError) as e:
        print(f"FAIL: {e}")
        return 1
    errs=check_manifest(m)
    if args.media and not errs:
        if args.media.is_file():
            errs+=check_media(m,args.media,args.decode,args.silent)
        else:
            errs.append("media missing")
    if errs:
        for e in errs: print("FAIL:",e)
        return 1
    print("PASS: manifest"+(" / ffprobe"+(" / full decode" if args.decode else "") if args.media else "")+"; visual, audio listening, rights and scientific claims still need review.")
    return 0
if __name__=="__main__":
    sys.exit(main())

