#!/usr/bin/env python3
"""Engine upgrade preview: renders one episode with the engine on main (before) and on this
branch (after), then builds a side-by-side video and comparison frames in engine_preview/.
Used only by .github/workflows/engine-preview.yml on the engine-v3 branch. Never posts anything."""
import json, shutil, subprocess, sys
from pathlib import Path

EP = sys.argv[1] if len(sys.argv) > 1 else "ep87"
root = Path(__file__).resolve().parent.parent
out = root / "engine_preview"; out.mkdir(exist_ok=True)
work = Path("/tmp/engine_preview"); shutil.rmtree(work, ignore_errors=True); work.mkdir()

def sh(*a): subprocess.run(a, check=True)

src = root / "episodes" / EP
for name in ("before", "after"):
    shutil.copytree(src, work / name, ignore=shutil.ignore_patterns("out"))

# The "after" copy also uses a few of the new opt-in tools the way a future episode would.
ep = json.loads((work / "after" / "episode.json").read_text())
S = ep["scenes"]
opt = {1: {"transition": "punch"}, 2: {"enter": "drop"}, 3: {"transition": "swipe"},
       5: {"transition": "iris"}, 6: {"enter": "pop"}, 9: {"enter": "spin"}, 13: {"enter": "pop"},
       17: {"transition": "swipe"}, 19: {"enter": "rise"}}
for i, d in opt.items():
    if i < len(S):
        S[i].update(d)
(work / "after" / "episode.json").write_text(json.dumps(ep, indent=1))

sh(sys.executable, str(root / "engine_main" / "nsu_render.py"), str(work / "before"))
sh(sys.executable, str(root / "engine" / "nsu_render.py"), str(work / "after"))
sh(sys.executable, str(root / "engine" / "nsu_render.py"), str(work / "after"), "--preview")

b = work / "before" / "out" / f"{EP}.mp4"; a = work / "after" / "out" / f"{EP}.mp4"
shutil.copy(b, out / f"{EP}_before.mp4"); shutil.copy(a, out / f"{EP}_after.mp4")
shutil.copy(work / "after" / "out" / "preview_sheet.jpg", out / f"{EP}_after_preview_sheet.jpg")
sh("ffmpeg", "-y", "-v", "error", "-i", str(b), "-i", str(a), "-filter_complex",
   "[0:v]scale=540:960[l];[1:v]scale=540:960[r];[l][r]hstack=inputs=2[v]", "-map", "[v]", "-map", "1:a",
   "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-c:a", "aac", "-b:a", "160k", "-shortest",
   "-movflags", "+faststart", str(out / f"{EP}_side_by_side.mp4"))
sh("ffmpeg", "-y", "-v", "error", "-i", str(out / f"{EP}_side_by_side.mp4"), "-vf",
   "select='eq(n\\,0)+eq(n\\,15)+eq(n\\,30)',scale=540:-1,tile=1x3", "-frames:v", "1", str(out / f"{EP}_opening_compare.jpg"))
print("done")
