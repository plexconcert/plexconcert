#!/usr/bin/env python3
"""Build the PlexConcert site into site/ (owner, 2026-12-15).

    python3 build.py

PlexConcert is the owner's professional page: team training, executive coaching and the four-week AI training
program, for companies. Same style as andreas.com.py (its company page's CSS is assets/base.css, its fonts are
assets/fonts/), and the hero keeps the original PlexConcert animation, one team lit at a time (assets/js/plex-animation.js,
copied byte for byte from ~/Desktop/dev/website, the old site).

Owner's choices: offer = team training, executive coaching, AI training program (no retreats; renamed 2026-12-15); the old site's numbers
and testimonials were not real and are gone, so nothing here claims results, clients or certifications; the
training program lives only here (andreas.com.py links to it); five languages, en de es fr pt, each in its own
folder (/, /de/, /es/, /fr/, /pt/), with a language menu on every page. es, fr and pt have no native review yet.

Pages per language: home, privacy, training program, learner demo, HR demo. Plus llms.txt (the whole site) and
training/llms.txt (the program in detail), sitemap.xml, robots.txt, CNAME. Texts: text/home/<lang>.json and
text/training/<lang>.json, same keys in every language.

The contact form posts to the owner's worker at api.andreas.com.py, which must list this site's origin
(see README.md). No cookies, no analytics, nothing loaded from other servers.
"""
import json
import re
import shutil
from html import escape
from pathlib import Path

import training as tr

HERE = Path(__file__).parent
OUT = HERE / "site"
DOMAIN = "www.plexconcert.com"
REGISTER = "https://wyobiz.wyo.gov/Business/FilingSearch.aspx"  # Wyoming business register; search by filing ID 2026-001908435
SITE = f"https://{DOMAIN}/"
LANGS = tr.LANGS
SUFFIX = tr.SUFFIX
HOME = {lang: json.loads((HERE / "text" / "home" / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}
WHATSAPP = "https://wa.me/595992886792"
SIGNAL = "https://signal.me/#eu/hYjO0MMCXIAsjQIgpnT6QlXPgyAL0eBl8CKT4kJ5V2OdUb-GMu1PwYcD_TX_SIsN"
FORM_ENDPOINT = "https://api.andreas.com.py/contact"

# kind -> symbolic file name per language, and its folder under the language folder
KINDS = {"home": ("index", ""), "privacy": ("privacy", "privacy/"), "page": ("training", "training/"),
         "learner": ("training-learner", "training/learner/"), "hr": ("training-hr", "training/hr/")}


def sym(kind: str, lang: str) -> str:
    return f"{KINDS[kind][0]}{SUFFIX[lang]}.html"


def address(kind: str, lang: str) -> str:
    return ("" if lang == "en" else f"{lang}/") + KINDS[kind][1]


ADDR = {sym(k, lang): address(k, lang) for k in KINDS for lang in LANGS}
ADDR.update({"training-llms.txt": "training/llms.txt", "llms.txt": "llms.txt", "site.css": "site.css",
             "favicon.svg": "favicon.svg"})
ADDR.update({f"previews/{f.name}": f"training/previews/{f.name}" for f in (HERE / "assets" / "previews").glob("*.webp")})

# the mark: four connected dots around one that glows, as in the animation. This is the site's first logo, which the
# owner chose again on 2026-12-15 over a coin-like PC logo and over dotted letters.
def mark(cls: str = "pc-mark") -> str:
    outer = [(10, 45), (24, 12), (50, 18), (55, 49)]
    ring = "M" + "L".join(f"{x} {y}" for x, y in outer) + "Z"
    spokes = "".join(f"M33 34L{x} {y}" for x, y in outer)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x, y in outer)
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true">'
            f'<path d="{ring}" fill="none" stroke="#7d92a8" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="{spokes}" fill="none" stroke="#f6861f" stroke-width="2.4" opacity=".75"/>'
            '<circle class="h" cx="33" cy="34" r="15" fill="#f6861f" opacity=".22"/>'
            f'<g fill="#7d92a8">{dots}</g><circle cx="33" cy="34" r="8" fill="#f6861f"/></svg>')


MARK = mark()
FAVICON = MARK.replace('class="pc-mark" ', 'xmlns="http://www.w3.org/2000/svg" ')

CSS = """
.pc-mark{width:1.8rem;height:1.8rem;flex:none}
.brand .pc-name{display:inline;opacity:1;font-weight:500}.brand .pc-name b{font-weight:750}
.pc-hero{position:relative;overflow:hidden;background:var(--night);color:#f2f6f9;min-height:min(46rem,92vh);display:flex;align-items:center}
.pc-hero canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.pc-hero .wrap{position:relative;z-index:2;width:100%;padding-top:clamp(4rem,10vw,7rem);padding-bottom:clamp(4rem,10vw,7rem);pointer-events:none}
.pc-hero .wrap a{pointer-events:auto}
.pc-word{font-family:var(--serif);font-weight:600;font-size:clamp(1.9rem,3.6vw,2.8rem);line-height:1;letter-spacing:-.02em;color:#fff;margin:0 0 clamp(1.4rem,3vw,2.2rem)}.pc-word{display:flex;align-items:center;gap:.4em}.pc-word b{font-weight:600}.pc-word span{color:var(--orange)}
.pc-word .pc-mark{width:clamp(3.2rem,5.6vw,4.5rem);height:auto;overflow:visible}
/* the glowing dot of the hero mark breathes, like the teams in the animation */
@media(prefers-reduced-motion:no-preference){.pc-live .h{animation:pc-glow 6s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
 @keyframes pc-glow{0%,100%{opacity:.14;transform:scale(.8)}50%{opacity:.38;transform:scale(1.35)}}}
.pc-hero .kicker{color:var(--mint);margin:0 0 1rem}
.pc-hero h1{font-family:var(--serif);font-weight:500;font-size:clamp(2.4rem,6.4vw,4.6rem);line-height:1.04;letter-spacing:-.025em;margin:0;max-width:21ch}
.pc-hero h1 b{font-weight:600;color:#fff}
.pc-hero .sub{max-width:34rem;margin:1.5rem 0 0;font-size:clamp(1.05rem,1.6vw,1.2rem);color:rgba(242,246,249,.82)}
.pc-hero .act{display:flex;flex-wrap:wrap;gap:.7rem;margin-top:2.2rem}
.pc-hero .pill.quiet{background:rgba(255,255,255,.12);color:#fff}
.pc-facts{display:grid;grid-template-columns:repeat(5,1fr);gap:0;margin:0;border-bottom:1px solid rgba(var(--line),.1)}
.pc-facts div{padding:1.4rem 1.2rem 1.4rem 0}.pc-facts dt{font-size:.82rem;opacity:.6}.pc-facts dd{margin:.2rem 0 0;font-weight:650}
.pc-facts small{display:block;font-weight:400;opacity:.65;font-size:.85rem}
.pc-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem;margin-top:2.5rem}
.pc-cards>div{background:var(--card);border-radius:1.1rem;padding:1.7rem;display:flex;flex-direction:column;gap:.6rem;box-shadow:0 1px 0 rgba(var(--line),.06)}
.pc-cards h3{margin:0;font-size:1.25rem}.pc-cards p{margin:0;opacity:.78}
.pc-cards .pill{align-self:flex-start;margin-top:auto}
.pc-cards>div.hl{background:var(--night);color:#f2f6f9}.pc-cards>div.hl p{opacity:.8}
.pc-btns{display:flex;flex-wrap:wrap;gap:.6rem;margin:2.2rem 0 0}
.pc-about{display:flex;gap:1.25rem;align-items:center;max-width:46rem}.pc-about .pc-mark{width:3.5rem;height:3.5rem}
.pc-about h2{margin:0 0 .4rem}.pc-about p{margin:0;opacity:.8}
.pc-priv{display:grid;gap:1.25rem;margin:2.5rem 0 clamp(3rem,7vw,5rem)}
.pc-priv>div{border:1px solid rgba(var(--line),.12);border-radius:1rem;padding:1.5rem}
.pc-priv h2{font-size:1.35rem;margin:0 0 .3rem;display:flex;gap:.6rem;align-items:baseline}.pc-priv h2 small{font-size:.8rem;font-weight:650;color:var(--label)}
.pc-priv p{margin:.4rem 0 0;opacity:.82}.pc-priv b{font-weight:650}
.signoff .pc-mark{width:clamp(5rem,12vw,7rem);height:auto;margin-bottom:1.5rem}
.pc-four{grid-template-columns:repeat(4,1fr)}.pc-two{grid-template-columns:1fr 1fr}
.pc-n{font-size:.8rem;font-weight:650;color:var(--label);opacity:1 !important}
.pc-lessons{list-style:none;margin:.35rem 0 0;padding:0;display:flex;flex-direction:column;gap:.55rem;font-size:.97rem;line-height:1.35}
.pc-lessons li{display:grid;grid-template-columns:1.6rem 1fr;align-items:baseline;opacity:.85}
.pc-lessons span{font-size:.78rem;font-weight:650;color:var(--label);font-variant-numeric:tabular-nums}
.pc-why{margin-top:2.5rem}
.pc-why>div{display:grid;grid-template-columns:3fr 4.5fr 4.5fr;gap:1rem 2.5rem;padding:1.6rem 0;border-top:1px solid rgba(var(--line),.14)}
.pc-why h3{margin:0;font-size:1.25rem;overflow-wrap:break-word}.pc-why p{margin:0;text-wrap:pretty}.pc-why p+p{margin-top:.3rem;opacity:.82}
.pc-why>div>*{min-width:0}
@media(max-width:860px){.pc-why>div{grid-template-columns:1fr;gap:.9rem}}
#lessons .pc-cards{align-items:stretch}#lessons .pc-cards>div{gap:.4rem}
.pc-cards .pill{margin-top:auto}
/* spacing: footer mark, demo links, labels above headings, dark sections */
footer .signoff{padding-top:clamp(3rem,6vw,4.5rem)}
.switch{display:flex;flex-wrap:wrap;gap:.7rem}
.explain .tag-demo{margin-bottom:.9rem}.explain h2{margin-top:.2rem}.head .kicker:has(.tag-demo){margin-bottom:1.1rem}
.on-dark.signal .three{padding-bottom:0}.tr-note{margin-top:2rem}
.tr-parts{margin-top:1.75rem}
.hr-card .hr-form select,.hr-card .hr-form input.wide{flex:1 1 100%}
.pc-priv h2 small{font-family:var(--sans)}
#demo .pc-cards>div:not(.hl){box-shadow:inset 0 0 0 1px rgba(var(--line),.14)}
.pc-cards>div>p:has(+.pill){margin-bottom:.9rem}
@media(max-width:600px){.pc-about{flex-direction:column;align-items:flex-start}}
.pc-hero .sub,.sub,.pc-cards p{text-wrap:pretty}.pc-cards p{overflow-wrap:break-word}
/* long words and long button labels in German, Spanish, French and Portuguese must not push a page sideways */
.pc-cards>*,.tr-demos>*,.hr-two>*,.hr-stats>*,.side>*,.hr-split>*{min-width:0}
.side>h2{font-size:clamp(1.9rem,3.2vw,2.6rem)}
@media(max-width:480px){.pill{white-space:normal;text-align:center;max-width:100%}.hr-card h4{flex-wrap:wrap;gap:.3rem}.hr-btns button,.hr-form button{max-width:100%}
 .hr-form input,.hr-form input.code,.hr-form select{flex:1 1 100%}.hr-sec,.hr-sum{padding-left:16px;padding-right:16px}h1,h2{overflow-wrap:break-word}}
@media(max-width:360px){.dhero h1,.hero h1,.pc-hero h1{font-size:2.1rem}h2,.head h2{font-size:1.8rem}.hr-stats{grid-template-columns:1fr !important}}
@media(max-width:1000px){.pc-four{grid-template-columns:1fr 1fr}}
/* design review 2026-12-16: balanced headlines, calmer price, labels of the five perspectives once on wide screens */
h1,h2,.said{text-wrap:balance}
.pc-facts dt{opacity:.72}.pc-facts small{opacity:.75}
.hint,.facts dt,.facts dd small,.tr-parts small,.a-head span,.hr-head .who span{opacity:.75}.pc-lessons li{opacity:1}
.price .amount.word{font-size:clamp(2.2rem,4.5vw,3.4rem);line-height:1.1}
.pc-about{align-items:flex-start}.pc-about .pc-mark{margin-top:.2rem}
@media(min-width:861px){.pc-why>div+div .pc-n{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.pc-why>div+div .pc-n+p{margin-top:0}
 .pc-why>div:first-child{align-items:end}.pc-why>div:first-child h3{align-self:start;padding-top:1.5rem}.pc-why>div:first-child>div{align-self:start}}
/* day and night: the button follows the device until someone chooses */
.daynight{flex:none;display:grid;place-items:center;width:2.2rem;height:2.2rem;border:0;border-radius:.5rem;background:none;color:inherit;cursor:pointer;padding:0}
.daynight:hover{background:rgba(var(--line),.07)}.daynight svg{width:1.15rem;height:1.15rem}.daynight .sun{display:none}
[data-theme=dark] .daynight .sun{display:block}[data-theme=dark] .daynight .moon{display:none}
html:not([data-theme]) .daynight{display:none}
@media(max-width:359px){.bar .daynight{width:1.9rem}}
.bar .wrap{gap:.8rem}.bar .langs{margin:0}
@media(max-width:1060px){.bar nav{display:none}}
[data-theme=dark]{color-scheme:dark;--page:#0e1c2b;--card:#182a3d;--glass:14,28,43;--line:205,222,238;--ink:#e9f0f6;--navy:#9cc7ee;--mist:#132436;--ice:#1b3247;
 --soft:#a9bac9;--text2:#c3d1dd;--off:#7f91a2;--label:#8ccdc7;--ok:#9fdcc4;--ok-bg:#16382f;--warn:#ffc48a;--warn-bg:#43290f;--new:#2b2a22;--edge:#34485b}
[data-theme=dark] .pc-cards>div.hl{box-shadow:inset 0 0 0 1px rgba(var(--line),.16)}
[data-theme=dark] :is(.a-head,.hr-head) svg [fill="#144574"]{fill:#6fa6da}
@media(max-width:860px){.pc-facts{padding:.8rem 0}.pc-facts div{padding:.6rem 1rem .6rem 0}}
[data-theme=dark] .phone,[data-theme=dark] .hrapp{box-shadow:0 24px 60px rgba(0,0,0,.4)}
@media(max-width:860px){.pc-facts{grid-template-columns:1fr 1fr}.pc-cards,.pc-four,.pc-two{grid-template-columns:1fr}}
"""

# the theme is set before the page is painted; only a choice made with the button is remembered, on the device
THEME_HEAD = ('<script>(function(){var t;try{t=localStorage.getItem("theme")}catch(e){}'
              'document.documentElement.dataset.theme=t==="dark"||t==="light"?t:matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"})()</script>')
THEME_JS = ('<script>(function(){var h=document.documentElement,b=document.querySelector(".daynight"),m=matchMedia("(prefers-color-scheme: dark)");'
            'function show(){b.setAttribute("aria-pressed",h.dataset.theme==="dark")}show();'
            'b.addEventListener("click",function(){h.dataset.theme=h.dataset.theme==="dark"?"light":"dark";show();try{localStorage.setItem("theme",h.dataset.theme)}catch(e){}});'
            'm.addEventListener("change",function(e){var t;try{t=localStorage.getItem("theme")}catch(x){}if(!t){h.dataset.theme=e.matches?"dark":"light";show()}})})();</script>')
DAYNIGHT = ('<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg>'
            '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/>'
            '<path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3 7 7M17 17l1.7 1.7M18.7 5.3 17 7M7 17l-1.7 1.7"/></svg>')

LANGS_JS = ('<script>(function(){var d=document.querySelector("details.langs");if(!d)return;document.addEventListener("click",'
            'function(e){if(!d.contains(e.target))d.open=false});document.addEventListener("keydown",function(e){if(e.key==="Escape")d.open=false})})();</script>')


def menu(kind: str, lang: str) -> str:
    label = HOME[lang]["site"]["lang_label"]
    shown = "".join(f'<i class="s-{c}">{tr.FLAGS[c]}<span>{c.upper()}</span></i>' for c in LANGS)
    items = "".join(f'<a href="{sym(kind, c)}" hreflang="{c}" lang="{c}">{tr.FLAGS[c]}<span>{HOME[c]["menu_name"]}</span></a>' for c in LANGS)
    return f'<details class="langs" data-lang="{lang}"><summary aria-label="{label}">{shown}{tr.CHEV}</summary><div class="menu">{items}</div></details>'


def frame(kind: str, lang: str, title: str, desc: str, nav: str, main: str, scripts: str = "") -> str:
    s = HOME[lang]["site"]
    home = sym("home", lang)
    here = SITE + address(kind, lang)
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE + address(kind, c)}">' for c in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE + address(kind, "en")}">'
    footer_llms = "training-llms.txt" if kind in ("page", "learner", "hr") else "llms.txt"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{here}">{alts}
<meta property="og:type" content="website"><meta property="og:url" content="{here}"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="site.css">
{THEME_HEAD}
</head>
<body>
<header class="bar"><div class="wrap">
  <a class="brand" href="{home}">{MARK}<span class="pc-name"><b>Plex</b>Concert</span></a>
  <nav>{nav}</nav>
  {menu(kind, lang)}
  <button class="daynight" type="button" aria-label="{s["night"]}" title="{s["night"]}">{DAYNIGHT}</button>
  <a class="pill sm" href="{home}#contact">{s["cta"]}</a>
</div></header>

{main}

<footer>
<a class="signoff" href="{home}">{MARK}<b>{s["signoff"]}</b><span>{s["signoff_by"]}</span></a>
<div class="wrap">
  <nav><a href="{sym("privacy", lang)}">{s["privacy_link"]}</a><a href="{footer_llms}">{s["llms_link"]}</a></nav>
  <p class="legal">{s["company_line"]} · <a href="{REGISTER}" target="_blank" rel="noopener noreferrer">{s["register_link"]}</a></p>
</div></footer>

<div class="dock"><a class="pill" href="{home}#contact">{s["cta"]}</a></div>
{LANGS_JS}
{THEME_JS}
{scripts}
</body>
</html>
"""


# ---------------------------------------------------------------- home

FORM_JS = """<script>
(function(){
  // nothing is sent before the button is pressed; the request goes to the owner's contact worker
  var L=%s,v=function(id){return document.getElementById(id).value.trim()};
  document.getElementById("send").addEventListener("click",function(){
    var b=this,note=document.getElementById("sendnote");function say(t){note.textContent=t;note.hidden=false}
    if(!v("reach")||!v("message")){say(L.missing);return}
    var f=[].slice.call(document.querySelectorAll("#formats input:checked")).map(function(i){return i.value}).join(", ");
    var text=L.head+"\\n"+L.company+": "+(v("company")||"-")+"\\n"+L.size+": "+(v("size")||"-")+"\\n"+L.formats+": "+(f||"-")+"\\n\\n"+v("message");
    b.disabled=true;say(L.sending);
    fetch("%s",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({name:v("name"),reach:v("reach"),message:text,website:v("website")})})
    .then(function(r){if(!r.ok)throw r.status;say(L.ok);document.getElementById("message").value=""})
    .catch(function(){say(L.fail)})
    .then(function(){b.disabled=false})});
})();
</script>"""


def home_main(lang: str) -> str:
    h, t = HOME[lang]["home"], tr.TEXT[lang]["page"]
    facts = "".join(f'<div><dt>{k}</dt><dd>{v}{f"<small>{x}</small>" if x else ""}</dd></div>' for k, v, x in h["facts"])
    rows = "\n".join(f"    <div><h3>{a}</h3><p>{b}</p></div>" for a, b in h["training_rows"])
    # each part: its lessons as a numbered list, one per line (the text joins them with " · ")
    parts, first = [], 1
    for a, n, x in t["parts"]:
        items = x.split(" · ")
        lis = "".join(f'<li><span>{first + i}</span>{it}</li>' for i, it in enumerate(items))
        parts.append(f'<div><p class="pc-n">{n}</p><h3>{a}</h3><ol class="pc-lessons">{lis}</ol></div>')
        first += len(items)
    assert first == 22, first
    parts = "".join(parts)
    demos = (f'<div><h3>{t["demo_learner_h3"]}</h3><p>{t["demo_learner_p"]}</p><a class="pill" href="{sym("learner", lang)}">{t["try_learner"]} ›</a></div>'
             f'<div class="hl"><h3>{t["demo_hr_h3"]}</h3><p>{t["demo_hr_p"]}</p><a class="pill" href="{sym("hr", lang)}">{t["try_hr"]} ›</a></div>')
    cards = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in h["offer"])
    w = h["why"]  # five perspectives: who, why change can be hard, how the program can help
    why = "\n".join(f'  <div><h3>{a}</h3><div><p class="pc-n">{w["hard"]}</p><p>{b}</p></div>'
                    f'<div><p class="pc-n">{w["helps"]}</p><p>{c}</p></div></div>' for a, b, c in w["rows"])
    steps = "\n".join(f"    <li><h3>{a}</h3><p>{b}</p></li>" for a, b in h["steps"])
    incl = "\n".join(f"    <li>{i}</li>" for i in h["incl"])
    faq = "\n".join(f"    <details><summary>{q}</summary><p>{a}</p></details>" for q, a in h["faq"])
    chips = "".join(f'<label><input type="checkbox" value="{f}"><span>{f}</span></label>' for f in h["f_formats"])
    return f"""<main id="top">
<div class="pc-hero"><canvas id="plex-canvas" aria-hidden="true"></canvas><div class="wrap">
  <p class="pc-word">{mark("pc-mark pc-live")}<b>Plex<span>Concert</span></b></p>
  <p class="kicker">{h["kicker"]}</p>
  <h1>{h["h1"]}</h1>
  <p class="sub">{h["sub"]}</p>
  <div class="act"><a class="pill" href="#contact">{h["cta1"]}</a><a class="pill quiet" href="#demo">{h["cta2"]}</a></div>
</div></div>
<div class="wrap"><dl class="pc-facts">{facts}</dl></div>

<section id="change"><div class="wrap">
  <div class="head"><h2>{w["h2"]}</h2><p class="sub">{w["sub"]}</p></div>
  <div class="pc-why">
{why}
  </div>
</div></section>

<section class="on-dark signal" id="training"><div class="wrap">
  <div class="head"><div><p class="kicker">{h["training_kicker"]}</p>
  <h2>{h["training_h2"]}</h2></div>
  <p class="sub">{h["training_sub"]}</p></div>
  <div class="three">
{rows}
  </div>
  <div class="pc-btns" style="justify-content:flex-end;padding-bottom:clamp(3rem,6vw,5rem)"><a class="pill" href="{sym("page", lang)}">{h["training_more"]} ›</a></div>
</div></section>

<section class="tiles-bg" id="lessons"><div class="wrap">
  <div class="head"><h2>{h["learn_h2"]}</h2><p class="sub">{h["learn_sub"]}</p></div>
  <div class="pc-cards pc-four">{parts}</div>
</div></section>

<section id="demo"><div class="wrap">
  <div class="head"><div><p class="kicker">{t["demo_kicker"]}</p><h2>{t["demo_h2"]}</h2></div><p class="sub">{t["demo_sub"]}</p></div>
  <div class="pc-cards pc-two">{demos}</div>
</div></section>

<section class="tiles-bg" id="offer"><div class="wrap">
  <div class="head"><h2>{h["offer_h2"]}</h2><p class="sub">{h["offer_sub"]}</p></div>
  <div class="pc-cards pc-two">{cards}</div>
</div></section>

<section class="how" id="how"><div class="wrap side">
  <h2>{h["how_h2"]}</h2>
  <ol class="steps">
{steps}
  </ol>
</div><div class="wrap">
  <p class="said">{h["said"]}</p>
</div></section>

<section class="price" id="price"><div class="wrap split">
  <div><p class="kicker">{h["price_kicker"]}</p>
  <p class="amount word">{h["amount"]}</p></div>
  <div>
  <ul class="incl">
{incl}
  </ul>
  <a class="pill" href="#contact">{h["cta1"]}</a>
  </div>
</div></section>

<section id="about"><div class="wrap"><div class="pc-about">{MARK}<div><h2>{h["about_h2"]}</h2><p>{h["about_p"]}</p></div></div></div></section>

<section id="questions"><div class="wrap side">
  <h2>{h["q_h2"]}</h2>
  <div class="faq">
{faq}
  </div>
</div></section>

<section class="on-dark" id="contact"><div class="wrap">
  <h2>{h["c_h2"]}</h2>
  <p class="sub">{h["c_sub"]}</p>
  <div class="contact">
    <form>
      <div class="pair"><input type="text" id="company" placeholder="{h["f_company"]}" aria-label="{h["f_company"]}" autocomplete="organization"><input type="text" id="size" placeholder="{h["f_size"]}" aria-label="{h["f_size"]}" inputmode="numeric"></div>
      <div class="pair"><input type="text" id="name" placeholder="{h["f_name"]}" aria-label="{h["f_name"]}" autocomplete="name"><input type="text" id="reach" placeholder="{h["f_reach"]}" aria-label="{h["f_reach"]}" autocomplete="email"></div>
      <input type="text" id="website" class="trap" tabindex="-1" autocomplete="off" aria-hidden="true">
      <fieldset class="chips" id="formats" aria-label="{h["f_formats_label"]}">{chips}</fieldset>
      <textarea rows="4" id="message" placeholder="{h["f_msg"]}" aria-label="{h["f_msg"]}"></textarea>
      <button class="pill" type="button" id="send">{h["f_send"]}</button>
      <p class="hint" id="sendnote" role="status" aria-live="polite" hidden></p>
      <p class="hint">{h["f_hint"]}</p>
    </form>
    <div class="ways">
      <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">WhatsApp <span>{h["quick"]}</span></a>
      <a href="{SIGNAL}" target="_blank" rel="noopener noreferrer">Signal <span>{h["private"]}</span></a>
      <p class="hint"><a class="more" href="{sym("privacy", lang)}">{h["channels"]} ›</a></p>
    </div>
  </div>
</div></section>
</main>"""


def home_scripts(lang: str) -> str:
    h = HOME[lang]["home"]
    labels = {"missing": h["f_missing"], "sending": h["f_sending"], "ok": h["f_ok"], "fail": h["f_fail"], "head": h["m_head"],
              "company": h["f_company"], "size": h["f_size"], "formats": h["f_formats_label"]}
    animation = (HERE / "assets" / "js" / "plex-animation.js").read_text(encoding="utf-8")
    return FORM_JS % (json.dumps(labels, ensure_ascii=False), FORM_ENDPOINT) + "\n<script>\n" + animation + "\n</script>"


def privacy_main(lang: str) -> str:
    p = HOME[lang]["privacy"]
    links = [SIGNAL, WHATSAPP, sym("home", lang) + "#contact"]
    cards = []
    for (name, tag, pro, con, go), href in zip(p["channels"], links):
        ext = ' target="_blank" rel="noopener noreferrer"' if href.startswith("http") else ""
        cards.append(f'<div><h2>{name}{f"<small>{tag}</small>" if tag else ""}</h2><p><b>{p["pros"]}:</b> {pro}</p><p><b>{p["cons"]}:</b> {con}</p>'
                     f'<p><a class="more" href="{href}"{ext}>{go} ›</a></p></div>')
    for key in ("site", "app", "company", "later"):
        text = p[key + "_p"].replace("{register}", f'<a href="{REGISTER}" target="_blank" rel="noopener noreferrer">').replace("{/register}", "</a>")
        cards.append(f'<div><h2>{p[key + "_h2"]}</h2><p>{text}</p></div>')
    return f"""<main id="top">
<div class="dhero"><div class="wrap narrow">
  <h1>{p["h1"]}</h1>
  <p>{p["sub"]}</p>
  <div class="pc-priv">{"".join(cards)}</div>
</div></div>
</main>"""


# ---------------------------------------------------------------- llms.txt

def llms() -> str:
    h = HOME["en"]["home"]
    offer = "\n".join(f"- {t}: {p}" for t, p in h["offer"])
    steps = "\n".join(f"- {a}: {b}" for a, b in h["steps"])
    faq = "\n".join(f"- {q} {a}" for q, a in h["faq"])
    w = h["why"]
    why = "\n".join(f"- {a}: {b} {c}" for a, b, c in w["rows"])
    langs = ", ".join(f"[{HOME[c]['menu_name']}]({SITE}{'' if c == 'en' else c + '/'})" for c in LANGS)
    return f"""# PlexConcert

> PlexConcert is the company practice of Andreas, coach and hypnotist. It offers three things: team training, executive coaching and an AI training program for teams. The AI training program: four weeks, 21 lessons of about 10 minutes a day, focus and calm first, then using AI the right way; learners sign in with generated usernames, so no names are stored. The program is in preparation and starts as a pilot. Team training "Calm and curious in change" (60 to 90 minutes, up to 12 people) and one-to-one executive coaching work with the program or on their own, online or in person, in English or German. Price on request after a short call.

## Offer

- AI training program (the main offer): {h["sub"]} Details, data protection and two clickable demos: {SITE}training/llms.txt
{offer}

## Why change can be hard, from five perspectives, and how the program can help

{w["sub"]}

{why}

## How it starts

{steps}

## Questions

{faq}

## Pages

- Home: {langs}
- [Training program]({SITE}training/), [learner demo]({SITE}training/learner/), [HR demo]({SITE}training/hr/)
- [Contact channels and privacy]({SITE}privacy/)
- Contact: the form on the home page, Signal or WhatsApp. Nothing on this site claims results, client numbers or certifications.

## Company

PlexConcert is operated by PlexConcert LLC, a limited liability company registered in Wyoming, USA (filing ID 2026-001908435; 5830 E 2nd St, Ste 7000 #33668, Casper, WY 82609, USA). Register: {REGISTER}
"""


# ---------------------------------------------------------------- assembling

def link(html: str, name: str) -> str:
    """Turn symbolic file names into addresses relative to the page."""
    up = "../" * ADDR[name].count("/")
    html = re.sub(r"(?<=\S)<br>", " <br>", html)  # some line breaks are hidden on phones; keep the space between words
    for key in sorted(ADDR, key=len, reverse=True):
        html = re.sub(rf'(href|src)="{re.escape(key)}(?=["#])', lambda m: f'{m[1]}="{(up + ADDR[key]) or "./"}', html)
    return html


def page(kind: str, lang: str) -> str:
    t = tr.TEXT[lang]
    nav_home = HOME[lang]["home"]["nav"]
    if kind == "home":
        ids = ["training", "lessons", "demo", "offer", "contact"]
        nav = "".join(f'<a href="#{i}">{w}</a>' for i, w in zip(ids, nav_home))
        return frame(kind, lang, HOME[lang]["home"]["title"], HOME[lang]["home"]["desc"], nav, home_main(lang), home_scripts(lang))
    if kind == "privacy":
        nav = f'<a href="{sym("home", lang)}#training">{nav_home[0]}</a><a href="{sym("home", lang)}#offer">{nav_home[3]}</a>'
        p = HOME[lang]["privacy"]
        return frame(kind, lang, p["title"], p["desc"], nav, privacy_main(lang))
    if kind == "page":
        ids = ["privacy", "lessons", "how", "demo", "questions"]
        nav = "".join(f'<a href="#{i}">{w}</a>' for i, w in zip(ids, t["page"]["nav"]))
        return frame(kind, lang, t["page"]["title"], t["page"]["desc"], nav, tr.page_main(lang), tr.DATES_JS)
    other = "hr" if kind == "learner" else "learner"
    nav = (f'<a href="{sym("page", lang)}">{t["page"]["back"]}</a>'
           f'<a href="{sym(other, lang)}">{t["page"]["try_hr" if other == "hr" else "try_learner"]}</a>')
    main = tr.learner_main(lang) if kind == "learner" else tr.hr_main(lang)
    if kind == "learner":
        js = tr.LEARNER_JS.replace("__S__", json.dumps({"lang": lang, "demo": t["demo"], "learner": t["learner"],
                                                       "lesson": "/training/lesson-6/" if lang == "de" else "/training/lesson-6-en/"}, ensure_ascii=False))
        js = js.replace("__RABBIT__", json.dumps(tr.RABBIT.format(s=30)))
    else:
        js = tr.HR_JS.replace("__S__", json.dumps({"lang": lang, "hr": t["hr"], "demo": t["demo"], "learner": {"departments": t["learner"]["departments"]}}, ensure_ascii=False))
    return frame(kind, lang, t[kind]["title"], t[kind]["desc"], nav, main, tr.DATES_JS + "<script>" + js + "</script>")


def check(html: str, name: str) -> None:
    for ref in re.findall(r'(?:href|src)="([^"#:]*)[#"]', html):
        if not ref:
            continue
        target = (OUT / ADDR[name] / ref).resolve()  # every page is a folder's index.html
        assert target.is_relative_to(OUT.resolve()), (name, ref)
        assert (target / "index.html").exists() or target.is_file(), (name, ref)
    assert "{business}" not in html and "__S__" not in html and "andreas.com.py\"" not in html, name
    assert "PlebCoach" not in html, name


def shape(x):
    return {k: shape(v) for k, v in x.items()} if isinstance(x, dict) else [shape(v) for v in x] if isinstance(x, list) else type(x).__name__


def main() -> None:
    for lang in LANGS:
        assert shape(HOME[lang]) == shape(HOME["en"]), f"text/home/{lang}.json does not match en.json"
        assert shape(tr.TEXT[lang]) == shape(tr.TEXT["en"]), f"text/training/{lang}.json does not match en.json"
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "fonts").mkdir(parents=True)
    for f in (HERE / "assets" / "fonts").glob("*.woff2"):
        shutil.copy(f, OUT / "fonts" / f.name)
    base = (HERE / "assets" / "base.css").read_text(encoding="utf-8")
    (OUT / "site.css").write_text(base + tr.CSS + CSS, encoding="utf-8")
    (OUT / "favicon.svg").write_text(FAVICON + "\n", encoding="utf-8")
    shutil.copytree(HERE / "assets" / "lesson-6", OUT / "training" / "lesson-6")  # sample lesson 6, German, copied from ai_training
    shutil.copytree(HERE / "assets" / "lesson-6-en", OUT / "training" / "lesson-6-en")  # the same lesson in English, for en, es, fr, pt
    shutil.copytree(HERE / "assets" / "previews", OUT / "training" / "previews")  # demo previews, from tools/make_previews.py
    pages = {}
    for lang in LANGS:
        for kind in KINDS:
            name = sym(kind, lang)
            html = link(page(kind, lang), name)
            path = OUT / ADDR[name] / "index.html"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(html, encoding="utf-8")
            pages[name] = html
    (OUT / "training").mkdir(exist_ok=True)
    (OUT / "training" / "llms.txt").write_text(tr.llms(), encoding="utf-8")
    (OUT / "llms.txt").write_text(llms(), encoding="utf-8")
    for name, html in pages.items():
        check(html, name)
    (OUT / "CNAME").write_text(DOMAIN + "\n")
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    urls = "".join(f"  <url><loc>{SITE}{ADDR[n]}</loc></url>\n" for n in pages)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print(f"wrote {len(pages)} pages, llms.txt, training/llms.txt, sitemap.xml into {OUT}")


if __name__ == "__main__":
    main()
