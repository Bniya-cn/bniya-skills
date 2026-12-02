#!/usr/bin/env python3
"""Offline transcription using a caller-owned model and media file."""
import argparse, json, subprocess
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--model", type=Path, required=True, help="Existing faster-whisper snapshot directory")
    p.add_argument("--language", help="Optional ISO language code, e.g. zh")
    p.add_argument("--out", required=True, type=Path, help="New JSON output file")
    args = p.parse_args()
    if not args.input.is_file() or not (args.model / "model.bin").is_file() or args.out.exists():
        p.error("Require a real input, local model.bin, and a fresh output")
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(args.input.resolve()),"-vn","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout
    model = WhisperModel(str(args.model.resolve()), device="cpu", compute_type="int8", cpu_threads=3, local_files_only=True)
    segments, info = model.transcribe(np.frombuffer(raw,dtype="<f4"), language=args.language, beam_size=1)
    result = {"language":info.language,"segments":[{"start":s.start,"end":s.end,"text":s.text.strip()} for s in segments]}
    if not result["segments"]: raise SystemExit("No speech segments detected")
    with args.out.open("x",encoding="utf-8") as f: json.dump(result,f,ensure_ascii=False,indent=2)

if __name__ == "__main__": main()
