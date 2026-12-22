"""Effects for the 23 Dec – 5 Jan queue.

brighten(html): white CTA buttons, shapes and swipe button on every non-white ground
                (white chip/swipe text only on dark grounds, where it stays readable).
animate_cover(html, out_mp4): renders a seamless 6 s loop of the cover (shapes spin/breathe,
                CTA pill pulses with a shine sweep, arrows nudge) as a 1080×1350 H.264 MP4.
                Instagram does not accept GIFs, so the moving cover is a carousel video slide.
"""
import os, re, shutil, subprocess, tempfile, pathlib
from kit import SP, FIT_JS

LIGHT = {"#FFFFFF", "#F2EDEA", "#FBF9FA"}
DARK = {"#282828", "#000000", "#2B65F5"}

def ground(html):
    m = re.search(r"class='slide' style='height:\d+px;background:(#[0-9A-Fa-f]{6})", html)
    return m.group(1).upper() if m else None

def brighten(html):
    g = ground(html)
    if g in LIGHT: return html
    css = (".shape path,.shape rect,.shape g,.seal svg path{fill:#fff!important}.seal span{color:#000!important}"
           ".pill{background:#fff!important;color:#000!important;box-shadow:0 10px 30px rgba(0,0,0,.18)}"
           ".pill .dot{background:#000!important;color:#fff!important}"
           ".abtn{border-color:#fff!important;background:#fff;color:#000}")
    if g in DARK:
        css += ".chip{color:#fff;border-color:#fff}.swipe{color:#fff}"
    return html.replace("</head>", f"<style>{css}</style></head>", 1)

ANIM_CSS = """
.a-spin90{animation:spin90 6s linear infinite}
.a-spin60{animation:spin60 6s linear infinite}
.a-breathe{animation:breathe 3s ease-in-out infinite}
.a-bob{animation:bob 3s ease-in-out infinite}
@keyframes spin90{0%{rotate:0deg;scale:1}25%{scale:1.07}50%{scale:1}75%{scale:1.07}100%{rotate:90deg;scale:1}}
@keyframes spin60{to{rotate:60deg}}
@keyframes breathe{0%,100%{scale:1;rotate:0deg}50%{scale:1.08;rotate:8deg}}
@keyframes bob{0%,100%{translate:0 0}50%{translate:-22px 26px}}
.pill{position:relative;overflow:hidden;transform-origin:left center;animation:pulse 3s ease-in-out infinite}
.pill::after{content:"";position:absolute;top:0;bottom:0;left:-40%;width:30%;background:linear-gradient(100deg,transparent,rgba(240,192,96,.6),transparent);transform:skewX(-18deg);animation:shine 3s ease-in-out infinite}
@keyframes pulse{0%,100%{scale:1}12%{scale:1.06}24%{scale:1}}
@keyframes shine{0%,30%{left:-40%}60%,100%{left:120%}}
.dot .arr,.abtn .arr{animation:nudge 1.5s ease-in-out infinite}
@keyframes nudge{0%,100%{translate:0 0}50%{translate:8px 0}}
.chip i{animation:blink 1.5s steps(1) infinite}
@keyframes blink{0%{opacity:1}50%{opacity:.25}}
"""
ANIM_JS = """
document.querySelectorAll('.shape').forEach(s=>{
  if(s.classList.contains('seal')) s.classList.add('a-breathe');
  else if(s.querySelector('g')) s.classList.add('a-spin60');
  else if(s.querySelector('rect')) s.classList.add('a-bob');
  else s.classList.add('a-spin90');
  s.style.transformBox='fill-box'; s.style.transformOrigin='center';
});
"""

def animate_cover(html, out_mp4, seconds=6, fps=24, h=1350):
    from playwright.sync_api import sync_playwright
    html = html.replace("</head>", f"<style>{ANIM_CSS}</style></head>", 1)
    tmpd = pathlib.Path(tempfile.mkdtemp(dir=SP / "build"))
    page_f = tmpd / "a.html"; page_f.write_text(html)
    n = seconds * fps
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": h}, device_scale_factor=1)
        pg.goto(f"file://{page_f}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        pg.evaluate(FIT_JS); pg.evaluate(ANIM_JS); pg.wait_for_timeout(100)
        el = pg.locator(".slide")
        for i in range(n):
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={i*1000/fps}}})")
            el.screenshot(path=str(tmpd / f"f{i:04d}.png"))
        b.close()
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(tmpd / "f%04d.png"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(fps),
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(out_mp4)], check=True)
    shutil.rmtree(tmpd)
