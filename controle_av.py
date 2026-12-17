"""Triagem local. Python 3.10+, FFmpeg, FFprobe e Pillow. Nunca publica."""
import argparse, hashlib, json, math, re, subprocess, sys
from fractions import Fraction
from pathlib import Path
from PIL import Image

def run(*args):
    return subprocess.run(args, capture_output=True, check=True, text=True,
                          encoding="utf8", errors="replace")

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda: f.read(1048576), b""):
            h.update(data)
    return h.hexdigest()

def check(info, volume, target):
    errors = []
    video, audio = [[s for s in info["streams"] if s["codec_type"] == kind]
                    for kind in ("video", "audio")]
    if len(video) != 1 or len(audio) != 1:
        return ["Esperado um vídeo e um áudio"]
    v, a = video[0], audio[0]
    if (v["width"], v["height"]) != target:
        errors.append("resolução")
    if v["codec_name"] != "h264" or a["codec_name"] != "aac":
        errors.append("codecs")
    fps = Fraction(v["avg_frame_rate"])
    if not 24 <= fps <= 30 or fps != Fraction(v["r_frame_rate"]):
        errors.append("taxa de quadros")
    if a["channels"] != 2 or a["sample_rate"] != "48000":
        errors.append("estéreo 48 kHz")
    if abs(float(v["duration"])-float(a["duration"])) > .25:
        errors.append("duração A/V")
    if not -17 <= float(volume["input_i"]) <= -15:
        errors.append("volume integrado")
    if not math.isfinite(float(volume["input_tp"])) or float(volume["input_tp"]) > -1:
        errors.append("pico real")
    return errors

def captions(data, duration):
    def sec(t):
        h, m, s, ms = map(int, re.split("[:,]", t))
        if m >= 60 or s >= 60:
            raise ValueError("tempo SRT inválido")
        return 3600*h + 60*m + s + ms/1000
    prev = 0
    pattern = r"(\d{2}:\d{2}:\d{2},\d{3})"
    for i, block in enumerate(re.split(r"\n\s*\n", data.strip()), 1):
        lines = block.splitlines()
        if len(lines)<3 or lines[0]!=str(i):
            return ["bloco SRT inválido"]
        m = re.fullmatch(pattern+" --> "+pattern, lines[1])
        if not m:
            return ["formato SRT"]
        start, end = map(sec, m.groups())
        if start < prev or end <= start or end > duration+.25:
            return [f"tempo SRT {i}"]
        prev = end
    return []

def main():
    p = argparse.ArgumentParser()
    p.add_argument("mp4", type=Path)
    p.add_argument("srt", type=Path)
    p.add_argument("artes", type=Path, nargs="+")
    p.add_argument("--perfil", choices=["hd","4k","short"], default="hd")
    args = p.parse_args()
    target = {"hd":(1920,1080),"4k":(3840,2160),"short":(1080,1920)}[args.perfil]
    src = args.mp4.resolve(strict=True)
    info = json.loads(run("ffprobe","-v","error","-show_streams","-show_format","-of","json",src).stdout)
    log = run("ffmpeg","-nostdin","-hide_banner","-nostats","-xerror","-i",src,
              "-map","0:v:0","-map","0:a:0","-vf","vfrdet","-af",
              "loudnorm=I=-16:TP=-1:LRA=11:print_format=json","-f","null","-").stderr
    volume = json.loads(re.search(r'\{\s*"input_i"[^}]+\}',log).group())
    errors = check(info,volume,target)
    if src.suffix.lower()!=".mp4" or "mp4" not in info["format"]["format_name"].split(","):
        errors.append("contêiner")
    if not re.search(r"VFR:0\.000000 \(0/",log):
        errors.append("cadência variável ou não medida")
    errors += captions(args.srt.read_text(encoding="utf-8-sig"),float(info["format"]["duration"]))
    sizes = []
    for art in args.artes:
        with Image.open(art) as image:
            image.load()
            sizes.append([art.name, *image.size])
            if image.width < target[0] or image.height < target[1]:
                errors.append("arte insuficiente: "+art.name)
    print(json.dumps(dict(resultado="CORREÇÃO" if errors else "REVISÃO HUMANA",
        sha256=digest(src), segundos=float(info["format"]["duration"]),
        lufs=volume["input_i"], dBTP=volume["input_tp"], artes=sizes, falhas=errors),
        ensure_ascii=False, indent=2))
    return int(bool(errors))

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError,
            AttributeError, ZeroDivisionError) as exc:
        print("INCONCLUSIVO:", exc, file=sys.stderr)
        sys.exit(2)
