"""Preview pictures of the learner and HR demos, desktop and phone, for the training page.

Takes screenshots of the built site (python3 build.py, then serve site/ locally) and writes
assets/previews/<lang>-<demo>-<desktop|phone>.webp. Run again when a demo changes:

    python3 tools/make_previews.py [http://localhost:8792]
"""
import subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "assets" / "previews"
BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8792").rstrip("/")
LANGS = ["en", "de", "es", "fr", "pt"]
DEMOS = {"learner": "training/learner/#lesson-6", "hr": "training/hr/"}  # #lesson-6 opens the lesson itself, full screen
START = {"learner": ".dsteps", "hr": ".hrapp"}  # the picture starts at the demo, not at the page title
SIZES = {"desktop": dict(viewport={"width": 1280, "height": 800}),
         "phone": dict(viewport={"width": 390, "height": 760}, is_mobile=True, has_touch=True, device_scale_factor=2)}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
        browser = pw.chromium.launch()
        for lang in LANGS:
            for demo, path in DEMOS.items():
                for size, opts in SIZES.items():
                    ctx = browser.new_context(**opts, color_scheme="light")
                    page = ctx.new_page()
                    page.goto(f"{BASE}/{'' if lang == 'en' else lang + '/'}{path}", wait_until="load")
                    page.wait_for_timeout(2500)  # lesson frame, fonts
                    page.add_style_tag(content=".dock{display:none!important}.bar{background:#fff!important;backdrop-filter:none!important}")  # no "Let's talk" bar; header opaque
                    page.evaluate("""s => { const e = document.querySelector(s);
                        const h = document.querySelector('header')?.offsetHeight || 60;
                        if (e) window.scrollTo(0, e.getBoundingClientRect().top + scrollY - h - 16); }""", START[demo])
                    page.wait_for_timeout(300)
                    png = Path(tmp) / "shot.png"
                    page.screenshot(path=str(png))
                    ctx.close()
                    width = "960" if size == "desktop" else "390"  # shown about 480 and 150 px wide; sharp on 2x screens
                    target = OUT / f"{lang}-{demo}-{size}.webp"
                    subprocess.run(["cwebp", "-quiet", "-q", "82", "-resize", width, "0", str(png), "-o", str(target)], check=True)
                    print(target.name)
        browser.close()


if __name__ == "__main__":
    main()
