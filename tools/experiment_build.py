#!/usr/bin/env python3
"""
Growth experiment builds (Dec 2026). Runs in GitHub Actions (.github/workflows/experiment.yml).
For every experiment/<id>/episode.json:
  1. voice it with the channel voice (Qwen3-TTS clone, same as tools/voice_job.py) if voiceover.wav is missing
  2. write exact word timing (nsu_voice --align) if missing
  3. render preview stills and the full video if episode.json or the voice changed since the last render
Keeps out/<name>.mp4, out/<name>_thumb.jpg, out/preview_sheet.jpg and out/timing.json.
"""
import hashlib, json, subprocess, sys, traceback
from pathlib import Path

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "tools"))
sys.path.insert(0, str(R / "engine"))


def digest(d):
    h = hashlib.sha256()
    for f in ("episode.json", "voiceover.wav", "voiceover_alignment.json"):
        p = d / f
        if p.exists():
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def main():
    only = set(sys.argv[1:])
    eps = [p.parent for p in sorted((R / "experiment").glob("*/episode.json")) if not only or p.parent.name in only]
    rec = None
    for d in eps:
        ep = json.loads((d / "episode.json").read_text())
        name = f"ep{str(ep.get('ep', 'xx')).zfill(2)}"
        try:
            if not (d / "voiceover.wav").exists():
                import voice_job as VJ
                import nsu_voice as V
                if rec is None:
                    rec = V.asr_setup()
                req = json.loads((d / "voice_request.json").read_text())
                VJ.voice_episode(d, req, rec)
                (d / "voiceover_alignment.json").unlink(missing_ok=True)
            if not (d / "voiceover_alignment.json").exists():
                subprocess.run([sys.executable, str(R / "engine" / "nsu_voice.py"), str(d), "--align"], check=True)
            out = d / "out"
            stamp = out / "built_from.txt"
            if (out / f"{name}.mp4").exists() and stamp.exists() and stamp.read_text().strip() == digest(d):
                print(f"{d.name}: up to date"); continue
            subprocess.run([sys.executable, str(R / "engine" / "nsu_render.py"), str(d), "--preview"], check=True)
            subprocess.run([sys.executable, str(R / "engine" / "nsu_render.py"), str(d), "--workers", "4"], check=True)
            for f in out.glob("preview_*.png"):
                f.unlink()
            for f in ("_mix.wav", "_engine.html"):
                (out / f).unlink(missing_ok=True)
            stamp.write_text(digest(d))
            (d / "build_error.txt").unlink(missing_ok=True)
            print(f"{d.name}: rendered {name}.mp4", flush=True)
        except Exception as e:
            (d / "build_error.txt").write_text(f"{type(e).__name__}: {e}\n{traceback.format_exc()[-3000:]}")
            print(f"{d.name}: FAILED {e}", flush=True)


if __name__ == "__main__":
    main()
