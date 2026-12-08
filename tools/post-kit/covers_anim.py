"""Animated case-study covers: full-bleed photo, headline on a frosted-glass panel, 6-second motion.

Outputs per cover (../out/cs2-covers/):
  <name>.jpg   final frame, 1080x1350 (static fallback / grid thumbnail)
  <name>.mp4   6 s, 30 fps, H.264 + silent AAC, 1080x1350 (Instagram carousel video item, not a Reel)
  <name>.gif   preview, 540x675, 15 fps

Motion is driven by a JS render(t) function so every frame is deterministic.
Run: python3 covers_anim.py
"""
import pathlib, subprocess, shutil
from kit import FONTFACES, logo, SP

HERE = pathlib.Path(__file__).resolve().parent
OUT = SP / "out" / "cs2-covers"
GOLD, CREAM = "#E4BC70", "#F6E7C8"
W, H, FPS, DUR = 1080, 1350, 30, 6.0
SM = HERE / "assets" / "swarna-mitra"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased;background:#2a0c11}
.bg{position:absolute;inset:-40px;background-size:cover;will-change:transform}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,6,10,.35) 0%,rgba(30,6,10,0) 22%,rgba(30,6,10,0) 45%,rgba(30,6,10,.55) 100%)}
.chip{position:absolute;top:56px;height:64px;display:flex;align-items:center;padding:0 26px;border-radius:999px;
  background:rgba(70,16,24,.32);backdrop-filter:blur(18px) saturate(140%);-webkit-backdrop-filter:blur(18px) saturate(140%);
  border:1px solid rgba(255,236,200,.22);color:#E4BC70;z-index:5}
.n{font-size:19px;font-weight:600;letter-spacing:.2em}
.logo{display:inline-flex;flex-direction:column;align-items:flex-start;line-height:1}
.lrow{display:flex;align-items:baseline;gap:.1em}
.lnew{font-family:'Playfair Display';font-style:italic;font-weight:800;font-size:.875em}
.lnarr{font-family:'Anton';font-size:1em;letter-spacing:.01em}
.lstudio{font-family:'Anton';font-size:.47em;letter-spacing:.04em;margin-left:2.2em;margin-top:.08em}
.glass{position:absolute;left:56px;right:56px;bottom:56px;padding:56px 56px 50px;border-radius:36px;z-index:4;
  background:linear-gradient(160deg,rgba(255,240,215,.16) 0%,rgba(90,20,30,.30) 38%,rgba(55,12,18,.50) 100%);
  backdrop-filter:blur(26px) saturate(150%);-webkit-backdrop-filter:blur(26px) saturate(150%);
  border:1.5px solid rgba(255,236,200,.28);box-shadow:0 30px 80px rgba(20,4,8,.45), inset 0 1px 0 rgba(255,245,225,.35)}
.kick{font-size:19px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:rgba(246,231,200,.78);margin-bottom:26px}
.h{text-transform:uppercase;letter-spacing:-.045em;line-height:1.02;color:#E4BC70}
.h>div{overflow:hidden;padding-bottom:4px}
.h span{display:inline-block;will-change:transform}
.r{font-weight:300}.b{font-weight:800}.i{font-weight:300;font-style:italic}
.sh{background:linear-gradient(100deg,#E4BC70 0%,#E4BC70 42%,#FFF4DC 50%,#E4BC70 58%,#E4BC70 100%);background-size:320% 100%;
  -webkit-background-clip:text;background-clip:text;color:transparent}
.foot{display:flex;justify-content:space-between;align-items:center;margin-top:40px;color:rgba(246,231,200,.82)}
.sw{display:flex;align-items:center;gap:16px;font-size:19px;font-weight:600;letter-spacing:.22em;text-transform:uppercase}
.ab{width:58px;height:58px;border-radius:50%;border:1.5px solid rgba(246,231,200,.6);display:grid;place-items:center}
.spark{position:absolute;z-index:6}
.card{position:absolute;z-index:3;border-radius:22px;overflow:hidden;box-shadow:0 30px 70px rgba(20,4,8,.5);border:1.5px solid rgba(255,236,200,.35);background:#1b0a0d}
.card .bar{height:34px;background:rgba(30,10,14,.92);display:flex;align-items:center;gap:8px;padding:0 16px}
.card .bar i{width:10px;height:10px;border-radius:50%;background:rgba(246,231,200,.45);display:block}
.card .bar span{margin-left:14px;font-size:13px;letter-spacing:.08em;color:rgba(246,231,200,.7)}
.card img{display:block;width:100%}
"""

ARROW = '<svg width="24" height="16" viewBox="0 0 120 80"><path d="M6 40h100M76 10l30 30-30 30" fill="none" stroke="currentColor" stroke-width="9"/></svg>'
SPARK = ('<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M50 0C53 34 66 47 100 50C66 53 53 66 50 100C47 66 34 53 0 50C34 47 47 34 50 0Z" fill="#F6E7C8"/></svg>')

JS = """
const E=t=>1-Math.pow(1-Math.max(0,Math.min(1,t)),3);           // easeOutCubic
const P=(t,a,b)=>Math.max(0,Math.min(1,(t-a)/(b-a)));
function render(t){
  const bg=document.querySelector('.bg'); const z=1.08-0.08*E(t/6);
  bg.style.transform=`scale(${z}) translateY(${(1-E(t/6))*-14}px)`;
  const g=document.querySelector('.glass'); const gp=E(P(t,.15,1.05));
  g.style.opacity=gp; g.style.transform=`translateY(${(1-gp)*70}px)`;
  document.querySelectorAll('.chip').forEach((c,i)=>{const p=E(P(t,.05+i*.1,.7+i*.1)); c.style.opacity=p; c.style.transform=`translateY(${(1-p)*-24}px)`;});
  const k=document.querySelector('.kick'); const kp=E(P(t,.65,1.2)); k.style.opacity=kp; k.style.transform=`translateY(${(1-kp)*16}px)`;
  document.querySelectorAll('.h span').forEach((s,i)=>{const p=E(P(t,.85+i*.2,1.5+i*.2)); s.style.transform=`translateY(${(1-p)*110}%)`; s.style.opacity=Math.min(1,p*1.6);});
  document.querySelectorAll('.sh').forEach(s=>{const p=P(t,2.3,3.6); s.style.backgroundPosition=`${100-p*100}% 0`;});
  const f=document.querySelector('.foot'); const fp=E(P(t,1.7,2.3)); f.style.opacity=fp;
  const ab=document.querySelector('.ab'); if(ab) ab.style.transform=`translateX(${t>2.3?Math.sin((t-2.3)*4.2)*7:0}px)`;
  document.querySelectorAll('.spark').forEach((s,i)=>{const on=E(P(t,1.2+i*.4,1.8+i*.4)); const pulse=1+0.18*Math.sin((t+i)*3.1);
    s.style.opacity=on*(0.75+0.25*Math.sin((t+i*1.3)*2.4)); s.style.transform=`scale(${on*pulse}) rotate(${t*22+i*30}deg)`;});
  const c=document.querySelector('.card'); if(c){const p=E(P(t,.45,1.35)); c.style.opacity=p;
    c.style.transform=`translate(${(1-p)*120}px, ${Math.sin(t*1.3)*6}px) rotate(${-3+(1-p)*4}deg)`;}
  const cr=document.querySelector('.crest'); if(cr){const p=E(P(t,.55,1.3)); cr.style.opacity=p; cr.style.transform=`scale(${.7+.3*p})`;}
  const cnt=document.querySelector('.count'); if(cnt){const p=E(P(t,1.1,2.9)); cnt.textContent=Math.round(139+(8388-139)*p).toLocaleString('en-IN');}
}
window.render=render; render(0);
"""

def html(bg, bgpos, kicker, lines, extra="", label="01 — 10", count_line=None, crest=None):
    def line(i, s, txt):
        cls = s + (" sh" if s == "b" else "")
        if count_line == i:
            txt = txt.replace("{COUNT}", '<b class="count" style="font-weight:800">139</b>')
        return f'<div><span class="{cls}">{txt}</span></div>'
    head = "".join(line(i, s, t) for i, (s, t) in enumerate(lines))
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTFACES}{CSS}</style></head><body><div class='slide'>"
            f"<div class='bg' style=\"background-image:url('file://{bg}');background-position:{bgpos}\"></div><div class='shade'></div>"
            f"<div class='chip' style='left:56px'>{logo(28, 'mono', GOLD)}</div>"
            f"<div class='chip' style='right:56px'><span class='n'>{label}</span></div>"
            f"{extra}"
            f"<div class='glass'>"
            + (f"<img class='crest' src='file://{crest}' style='display:block;width:120px;margin-bottom:28px'>" if crest else "")
            + f"<div class='kick'>{kicker}</div><div class='h' style='font-size:84px'>{head}</div>"
            f"<div class='foot'><span class='sw' style='letter-spacing:.2em'>Case study 01 · Swarna Mitra</span>"
            f"<span class='sw'>Swipe<span class='ab'>{ARROW}</span></span></div></div>"
            f"<div class='spark' style='right:98px;bottom:420px;width:46px;height:46px'>{SPARK}</div>"
            f"<div class='spark' style='right:150px;bottom:480px;width:22px;height:22px'>{SPARK}</div>"
            f"</div><script>{JS}</script></body></html>")

COVERS = [
    ("part-1-cover", html(SM / "bg_bust.jpg", "50% 30%", "Part 1 · The website",
        [("i", "POV: your silver"), ("r", "store finally"), ("b", "looks like gold.")],
        extra=(f"<div class='card' style='left:300px;top:170px;width:700px'><div class='bar'><i></i><i></i><i></i><span>swarnamitra.store</span></div>"
               f"<img src='file://{SM / 'hero_raw.png'}'></div>"), label="01 — 10")),
    ("part-2-cover", html(SM / "bg_rakhi.jpg", "44% 50%", "Part 2 · The identity",
        [("i", "The logo glow-up"), ("r", "nobody noticed."), ("b", "Everyone felt it.")],
        crest=SM / "new_crest.png", label="01 — 08")),
    ("part-3-cover", html(SM / "bg_model.jpg", "50% 28%", "Part 3 · Social + performance",
        [("b", "139 → {COUNT}"), ("r", "visits a month."), ("i", "Here’s how.")],
        label="01 — 10", count_line=0)),
]

def main():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True); tmp = SP / "build" / "frames"; tmp.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for name, doc in COVERS:
            f = SP / "build" / f"{name}.html"; f.write_text(doc)
            pg.goto(f"file://{f}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            for old in tmp.glob("*.png"): old.unlink()
            n = int(DUR * FPS)
            for i in range(n + 1):
                pg.evaluate(f"render({i / FPS})")
                pg.screenshot(path=str(tmp / f"f{i:04d}.png"))
            Image.open(tmp / f"f{n:04d}.png").convert("RGB").save(OUT / f"{name}.jpg", quality=93)
            mp4, gif = OUT / f"{name}.mp4", OUT / f"{name}.gif"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "f%04d.png"),
                            "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            "-c:a", "aac", "-b:a", "64k", str(mp4)], check=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "f%04d.png"),
                            "-vf", "fps=15,scale=540:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=sierra2_4a",
                            "-loop", "0", str(gif)], check=True)
            print("done", name)
        b.close()

if __name__ == "__main__":
    main()
