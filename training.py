"""The training program's pages on PlexConcert: content and behaviour (owner, 2026-12-15).

Imported by build.py, which puts each page into the site frame. For each language (en, de, es, fr, pt):
the program page, a clickable learner demo and an HR demo. Texts: text/training/<lang>.json, same keys in
every language (en.json is the source; es, fr and pt have no native review yet).

The program: 21 lessons of about 10 minutes, focus and calm first, then using AI the right way, delivered by
the training app designed in ../ai_training (spec: docs/superpowers/specs/2026-12-12-training-delivery-design.md,
curriculum: content/curricula/ai-at-work.md). The app is not built yet: the page says "in preparation", and both
demos run in demo mode, with sample data, a demo bar, and every feature that does not work greyed out with
"soon" (never a dead link). Dates are written by the browser in the page's language (Intl).
Nothing invented: no certifications, customer names or numbers the design does not give.

Links use symbolic file names (training-de.html, index-de.html, ...); build.py turns them into addresses.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
LANGS = ["en", "de", "es", "fr", "pt"]
SUFFIX = {lang: "" if lang == "en" else f"-{lang}" for lang in LANGS}
BUSINESS = {lang: f"index{SUFFIX[lang]}.html" for lang in LANGS}  # the home page, where the offer and the form are
TEXT = {lang: json.loads((HERE / "text" / "training" / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}
KINDS = {"page": "training", "learner": "training-learner", "hr": "training-hr"}

def file(kind: str, lang: str) -> str:
    return f"{KINDS[kind]}{SUFFIX[lang]}.html"


# flags for the language menu: en, de, es as on the rest of the site, plus France and Brazil
FLAGS = {
    "en": '<svg viewBox="0 0 60 42" aria-hidden="true"><rect width="60" height="42" fill="#012169"/><path d="M0 0L60 42M60 0L0 42" stroke="#fff" stroke-width="8" fill="none"/><path d="M0 0L60 42M60 0L0 42" stroke="#C8102E" stroke-width="3" fill="none"/><path d="M30 0V42M0 21H60" stroke="#fff" stroke-width="14" fill="none"/><path d="M30 0V42M0 21H60" stroke="#C8102E" stroke-width="8" fill="none"/></svg>',
    "de": '<svg viewBox="0 0 60 42" aria-hidden="true"><rect width="60" height="14" fill="#000"/><rect y="14" width="60" height="14" fill="#DD0000"/><rect y="28" width="60" height="14" fill="#FFCE00"/></svg>',
    "es": '<svg viewBox="0 0 60 42" aria-hidden="true"><rect width="60" height="42" fill="#AA151B"/><rect y="10.5" width="60" height="21" fill="#F1BF00"/></svg>',
    "fr": '<svg viewBox="0 0 60 42" aria-hidden="true"><rect width="20" height="42" fill="#002654"/><rect x="20" width="20" height="42" fill="#fff"/><rect x="40" width="20" height="42" fill="#CE1126"/></svg>',
    "pt": '<svg viewBox="0 0 60 42" aria-hidden="true"><rect width="60" height="42" fill="#009C3B"/><path d="M30 5L55 21L30 37L5 21Z" fill="#FFDF00"/><circle cx="30" cy="21" r="9" fill="#002776"/></svg>',
}
CHEV = '<svg class="chev" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# the invented company's logo: an original cartoon rabbit (also in the mockup)
RABBIT = ('<svg viewBox="0 0 64 64" width="{s}" height="{s}" aria-hidden="true">'
          '<path d="M21 31 C14 16 16 3 22 3 C28 3 30 16 29 30 Z" fill="#144574"/>'
          '<path d="M35 30 C36 17 43 8 50 10 C56 12 50 21 43 31 Z" fill="#144574"/>'
          '<circle cx="32" cy="41" r="18" fill="#144574"/><ellipse cx="32" cy="47" rx="11" ry="8" fill="#b1d9d5"/>'
          '<circle cx="25" cy="37" r="3.6" fill="#fff"/><circle cx="39" cy="37" r="3.6" fill="#fff"/>'
          '<circle cx="26" cy="37.5" r="1.8" fill="#06182b"/><circle cx="40" cy="37.5" r="1.8" fill="#06182b"/>'
          '<ellipse cx="32" cy="44" rx="3" ry="2.2" fill="#f6861f"/></svg>')

CSS = """
.langs[data-lang=fr] .s-fr,.langs[data-lang=pt] .s-pt{display:flex}
.langs[data-lang=fr] a[hreflang=fr],.langs[data-lang=pt] a[hreflang=pt]{font-weight:650;background:rgba(var(--line),.06)}
.tr-parts{list-style:none;margin:0;padding:0}
.tr-parts li{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:1.5rem;padding:1.35rem 0;border-top:1px solid rgba(var(--line),.1)}
.tr-parts h3{margin:0;font-size:1.05rem}.tr-parts small{display:block;opacity:.6;font-size:.85rem;margin-top:.25rem}
.tr-parts p{margin:0;opacity:.78;font-size:1rem}
#own .side>div>h2{font-size:clamp(1.9rem,3.2vw,2.6rem)}
.tr-own{list-style:none;margin:2rem 0 0;padding:0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1.5rem 2rem}
.tr-own li{padding-top:1.1rem;border-top:1px solid rgba(var(--line),.1)}.tr-own h3{margin:0 0 .35rem;font-size:1.05rem}.tr-own p{margin:0;opacity:.78;font-size:1rem}
.tr-skeptic{margin:2rem 0 0;padding:1.25rem 1.4rem;border-radius:.8rem;background:var(--ice)}
.tr-skeptic h3{margin:0 0 .35rem;font-size:1.05rem}.tr-skeptic p{margin:0;font-size:1rem}
.tr-note{margin:2.5rem 0 0 auto;max-width:44rem;padding:1.25rem 1.4rem;border-radius:.8rem;background:rgba(255,255,255,.08);font-size:.98rem}
.tr-note b{color:var(--mint)}
.tr-demos{display:grid;grid-template-columns:1fr 1fr;gap:1.25rem;margin-top:2.5rem}
.tr-demos>div{border:1px solid rgba(var(--line),.12);border-radius:1rem;padding:1.6rem;display:flex;flex-direction:column;gap:.6rem;background:var(--card)}
.tr-demos h3{margin:0;font-size:1.2rem}.tr-demos p{margin:0 0 .6rem;opacity:.78}
.tr-demos .pill{align-self:flex-start;margin-top:auto}
.tag-demo{display:inline-block;background:var(--orange);color:#1c1204;font-weight:700;font-size:.7rem;letter-spacing:.06em;text-transform:uppercase;padding:.2rem .6rem;border-radius:999px}
.dbar{background:var(--night);color:#e8f4f9;border-radius:.8rem;padding:.6rem 1rem;display:flex;flex-wrap:wrap;align-items:center;gap:.4rem .8rem;font-size:.9rem}
.dbar button{margin-left:auto;background:rgba(255,255,255,.12);color:#fff;border:0;border-radius:999px;padding:.35rem .9rem;font:600 .82rem var(--sans);cursor:pointer}
.soon{display:inline-block;font-size:.66rem;font-weight:650;text-transform:uppercase;letter-spacing:.05em;background:var(--mist);border:1px solid var(--edge);color:var(--soft);border-radius:999px;padding:.05rem .4rem;margin-left:.3rem;vertical-align:middle}
[aria-disabled=true]{color:var(--off) !important;cursor:not-allowed !important;background:var(--mist) !important;border-color:var(--edge) !important}
.dhero{padding:clamp(2.5rem,6vw,4rem) 0 1.5rem}.dhero h1{font-size:clamp(2rem,5vw,3.2rem);margin:0}.dhero p{max-width:40rem;opacity:.75;margin:.75rem 0 0}
.dgrid{display:grid;grid-template-columns:390px minmax(0,1fr);gap:clamp(1.5rem,5vw,4rem);align-items:start;margin:1.25rem 0 clamp(3rem,7vw,5rem)}
.dgrid>.dbar{grid-column:1/-1}
.phone{border:1px solid rgba(var(--line),.14);border-radius:28px;overflow:hidden;box-shadow:0 24px 60px rgba(6,24,43,.13);background:var(--card);min-height:760px;display:flex;flex-direction:column;font-size:16px;line-height:1.5}
.explain{position:sticky;top:5rem}.explain h2{font-size:clamp(1.5rem,3vw,2rem);margin:.6rem 0 .6rem}.explain p{opacity:.8;max-width:34rem}
.dsteps{position:sticky;top:56px;z-index:5;background:var(--page);padding:.7rem 0 .75rem;margin-top:1rem}.dsteps p{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 1rem;margin:0 0 .45rem;font-size:.95rem}.dsteps div{display:flex;gap:.3rem}.dsteps i{flex:1;height:.4rem;border-radius:99px;background:rgba(var(--line),.15)}.dsteps i.on{background:var(--orange)}.dsteps+.dgrid{margin-top:.5rem}.dsteps+.dgrid .explain{top:9rem}
.switch{margin-top:2rem}
.a-head{display:flex;align-items:center;gap:10px;padding:16px 24px 0}.a-head b{font-weight:650}.a-head span{opacity:.6;font-weight:400}
.a-top{background:var(--ice);padding:16px 24px 24px}.a-body{padding:16px 24px 0;flex:1}.a-foot{padding:16px 24px 22px;display:flex;flex-direction:column;gap:10px}
.a-kick{margin:6px 0 0;font-size:13px;font-weight:650;color:var(--navy)}
.a-h1{font-family:var(--serif);font-weight:500;font-size:30px;line-height:1.12;letter-spacing:-.02em;margin:6px 0 0}.a-h1 b{font-weight:700}
.a-p{margin:10px 0 0;color:var(--text2);font-size:15.5px}.a-small{margin:0;font-size:13px;color:var(--soft)}
.a-btn{display:block;width:100%;text-align:center;font:600 16px/1 var(--sans);padding:15px;border-radius:999px;background:var(--orange);color:#1c1204;border:0;cursor:pointer}
.a-btn.ghost{background:transparent;color:var(--navy);text-decoration:underline;padding:6px;font-size:14px}
.a-btn[disabled]{background:var(--mist);color:var(--off);cursor:default}
.a-btn.ghost[aria-disabled=true]{text-decoration:none;background:transparent !important}
.a-names{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 0}
.a-names button{font:500 14.5px var(--sans);padding:9px 12px;border-radius:10px;border:1px solid rgba(var(--line),.2);background:var(--card);color:var(--ink);cursor:pointer}
.a-names button[aria-pressed=true]{border:2px solid var(--navy);background:var(--ice);padding:8px 11px}
.a-names .more{border-style:dashed;color:var(--navy)}
.a-opts .a-names button{display:inline-block;width:auto;margin:0;text-align:center}
.a-field{display:block;margin:14px 0 0;font-size:14px;font-weight:600}
.a-field input,.a-field select{display:block;width:100%;margin-top:6px;font:400 16px var(--sans);padding:11px 12px;border-radius:10px;border:1px solid rgba(var(--line),.22);background:var(--card);color:var(--ink)}
.a-box{margin-top:14px;padding:14px 16px;border-radius:12px;background:var(--mist)}
.a-code{font:650 22px/1.2 ui-monospace,Menlo,monospace;letter-spacing:.06em;margin:4px 0 6px}
.a-big{font-family:var(--serif);font-size:30px;font-weight:600;margin:2px 0 0}
.a-dl{margin:0;font-size:15px}.a-dl div{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-top:1px solid rgba(var(--line),.14)}.a-dl div:last-child{border-bottom:1px solid rgba(var(--line),.14)}
.a-dl dt{color:var(--soft)}.a-dl dd{margin:0;font-weight:600;text-align:right}
.a-h2{margin:16px 0 2px;font-size:12.5px;font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
.a-ol{list-style:none;margin:0;padding:0}.a-ol li{display:grid;grid-template-columns:30px 1fr;gap:10px;padding:9px 0;border-bottom:1px solid rgba(var(--line),.14);font-size:15px}
.a-ol li span:first-child{font-family:var(--serif);font-size:26px;line-height:1;color:var(--navy)}
.a-bars{display:flex;gap:3px;margin-top:12px}.a-bars i{flex:1;height:6px;border-radius:3px;background:rgba(var(--line),.14)}.a-bars i.d{background:var(--navy)}.a-bars i.t{background:var(--orange)}
.a-meta{display:flex;justify-content:space-between;font-size:13.5px;color:var(--soft);margin-top:8px}
.a-plan{list-style:none;margin:0;padding:0;font-size:14px}.a-plan li{display:grid;grid-template-columns:24px 1fr auto;gap:8px;align-items:center;padding:4px 0;border-bottom:1px solid rgba(var(--line),.08)}
.a-plan li .n{color:var(--soft);font-variant-numeric:tabular-nums}.a-plan li.d{color:var(--soft)}.a-plan li.d .r::after{content:"✓";color:var(--navy);font-weight:700}
.a-plan li.t{font-weight:650}.a-plan .r{font-size:12.5px;color:var(--soft)}.a-plan li.t .r{color:#1c1204;background:var(--orange);border-radius:999px;padding:1px 8px;font-weight:650}
.a-steps{display:flex;gap:4px;margin-top:10px}.a-steps i{flex:1;height:4px;border-radius:2px;background:rgba(var(--line),.14)}.a-steps i.on{background:var(--navy)}
.a-video{background:var(--night);border-radius:12px;overflow:hidden;margin-top:6px}
.a-screen{position:relative;height:190px;display:grid;place-items:center}
.a-screen .tv{position:absolute;left:50%;top:50%;width:150px;height:92px;margin:-56px 0 0 -75px;border:2px solid var(--mint);border-radius:6px}
.a-screen .tick{position:absolute;bottom:18px;left:96px;width:40px;height:4px;border-radius:2px;background:var(--teal)}
.a-play{position:relative;width:58px;height:58px;border-radius:50%;border:0;background:var(--orange);cursor:pointer;display:grid;place-items:center}
.a-play svg{width:22px;height:22px}
.a-ctrl{padding:10px 12px 12px;color:#e8f4f9}
.a-track{position:relative;height:18px}
.a-track .w,.a-track .p{position:absolute;top:7px;left:0;height:4px;border-radius:2px}.a-track .w{background:rgba(177,217,213,.35)}.a-track .p{background:var(--orange)}
.a-track .bg{position:absolute;top:7px;left:0;right:0;height:4px;border-radius:2px;background:rgba(255,255,255,.15)}
.a-track input{position:absolute;inset:0;width:100%;margin:0;opacity:0;cursor:pointer}
.a-time{display:flex;justify-content:space-between;font-size:12.5px;opacity:.85}
.a-msg{min-height:42px;margin:10px 0 0;font-size:14px;color:var(--ok)}.a-msg.warn{color:var(--warn)}
.a-details{margin-top:4px;font-size:14px}.a-details summary{cursor:pointer;color:var(--navy);font-weight:600}
.a-opts{border:0;margin:14px 0 0;padding:0}.a-opts legend{font-size:13px;color:var(--soft);margin-bottom:6px;padding:0}
.a-opts button{display:flex;gap:12px;align-items:center;width:100%;text-align:left;font:500 15px/1.35 var(--sans);padding:12px 14px;margin-top:8px;border-radius:12px;border:1px solid rgba(var(--line),.2);background:var(--card);color:var(--ink);cursor:pointer}
.a-opts button i{flex:none;width:18px;height:18px;border-radius:50%;border:2px solid rgba(var(--line),.35)}
.a-opts button[aria-pressed=true]{border:2px solid var(--navy);background:var(--mist);padding:11px 13px}.a-opts button[aria-pressed=true] i{border:5px solid var(--navy)}
.a-fb{margin-top:12px;padding:12px 14px;border-radius:12px;font-size:14.5px}.a-fb p{margin:0}.a-fb.bad{background:var(--warn-bg)}.a-fb.ok{background:var(--ok-bg)}
.a-fb b{display:block;margin-bottom:2px}.a-fb button{margin-top:6px;background:none;border:0;padding:0;color:var(--navy);text-decoration:underline;font:600 14px var(--sans);cursor:pointer}
.hrapp{border:1px solid rgba(var(--line),.14);border-radius:18px;overflow:hidden;box-shadow:0 24px 60px rgba(6,24,43,.1);background:var(--card);font-size:15.5px}
.hr-head{display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px;padding:12px 24px;border-bottom:1px solid rgba(var(--line),.08)}
.hr-head .who{display:flex;align-items:center;gap:10px;margin-right:auto;font-weight:650}.hr-head .who span{font-weight:400;opacity:.6}
.hr-nav{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px}.hr-nav a{text-decoration:none;color:var(--text2)}.hr-nav a.on{font-weight:650;color:var(--ink)}
.hr-nav [aria-disabled=true]{background:none !important}
.hr-url{font-size:13px;color:var(--soft)}
.hr-sum{background:var(--ice);padding:24px}.hr-sum .k{margin:0;font-size:13px;font-weight:650;color:var(--navy)}
.hr-sum h3{font-family:var(--serif);font-weight:500;font-size:28px;margin:4px 0 14px}
.hr-facts{display:flex;flex-wrap:wrap;gap:10px 40px;font-size:14.5px}.hr-facts dt{color:var(--soft);font-size:13px}.hr-facts dd{margin:0;font-weight:600}.hr-facts small{display:block;font-weight:400;color:var(--soft)}
.hr-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
.hr-stats div{background:var(--card);border-radius:12px;padding:12px 14px}.hr-stats b{font-family:var(--serif);font-size:30px;font-weight:600;display:block;line-height:1.1}
.hr-stats span{display:block;font-weight:600}.hr-stats small{color:var(--soft);font-size:13px}
.hr-sec{padding:24px}.hr-sec+.hr-sec{border-top:1px solid rgba(var(--line),.08)}.hr-sec h3{margin:0 0 12px;font-size:1.15rem}
.hr-two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.hr-card{border:1px solid rgba(var(--line),.14);border-radius:14px;padding:16px 18px}
.hr-card h4{margin:0;display:flex;justify-content:space-between;align-items:center;font-size:1rem}
.hr-card p{margin:6px 0 0;font-size:14.5px;color:var(--text2)}
.hr-chip{font-size:12px;font-weight:650;border-radius:999px;padding:2px 9px;background:var(--ok-bg);color:var(--ok)}.hr-chip.off{background:var(--mist);color:var(--soft)}
.hr-link{font:600 14.5px ui-monospace,Menlo,monospace;background:var(--mist);border-radius:8px;padding:8px 10px;margin-top:10px;word-break:break-all}
.hr-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.hr-btns button{font:600 13.5px var(--sans);padding:8px 14px;border-radius:999px;border:1px solid rgba(var(--line),.2);background:var(--card);color:var(--ink);cursor:pointer}
.hr-btns button.main{background:var(--orange);border-color:var(--orange);color:#1c1204}
.hr-say{min-height:1.4em;margin:8px 0 0;font-size:13.5px;color:var(--ok)}
.hr-table{width:100%;border-collapse:collapse;font-size:14px;margin-top:14px}
.hr-table th{text-align:left;font-size:12.5px;font-weight:650;color:var(--soft);padding:8px 10px;border-bottom:1px solid rgba(var(--line),.16)}
.hr-table td{padding:9px 10px;border-bottom:1px solid rgba(var(--line),.08)}.hr-table td:first-child{font-family:ui-monospace,Menlo,monospace;font-weight:600}
.hr-table tr.new td{background:var(--new)}
.st{font-size:12.5px;font-weight:650;border-radius:999px;padding:2px 9px}.st.ok{background:var(--ok-bg);color:var(--ok)}.st.behind{background:var(--warn-bg);color:var(--warn)}.st.none{background:var(--mist);color:var(--soft)}
.meter{display:inline-block;width:60px;height:5px;border-radius:3px;background:rgba(var(--line),.12);margin-right:8px;vertical-align:middle;overflow:hidden}.meter i{display:block;height:100%;background:var(--navy)}
.hr-scroll{overflow-x:auto}
.hr-form{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;align-items:center}
.hr-form input,.hr-form select{font:500 14.5px var(--sans);padding:8px 12px;border:1px solid rgba(var(--line),.22);border-radius:10px;background:var(--card);color:var(--ink);min-width:0;flex:1 1 9rem}
.hr-form input.mono{font-family:ui-monospace,Menlo,monospace}.hr-form input.code{flex:0 1 8rem;text-transform:uppercase}.hr-form input.wide{flex:2 1 16rem}
.hr-form button,.hr-btns a.btn{font:600 13.5px var(--sans);padding:8px 14px;border-radius:999px;border:1px solid rgba(var(--line),.2);background:var(--card);color:var(--ink);cursor:pointer}
.hr-form button.main{background:var(--orange);border-color:var(--orange);color:#1c1204}
.hr-cert{--ink:#0b2540;--text2:#2c4157;--soft:#4a5d70;--line:11,37,64;border:1px solid rgba(var(--line),.18);border-radius:6px;padding:18px 20px;background:#fffdf8;box-shadow:inset 0 0 0 5px #fff,inset 0 0 0 6px rgba(var(--line),.12);text-align:center;font-size:13.5px;color:var(--text2)}
.hr-cert .w{font-family:var(--serif);font-size:26px;font-weight:500;color:var(--ink);margin:4px 0}
.hr-cert .c{font-weight:650;color:var(--ink);margin:2px 0 10px}.hr-cert .m{font:600 14px ui-monospace,Menlo,monospace;color:var(--ink)}
.hr-cert .n{margin-top:14px;text-align:left;border-bottom:1px solid #9aa8b5;padding-bottom:2px}
.hr-cert dl{display:flex;justify-content:center;gap:28px;margin:10px 0 0}.hr-cert dt{font-size:12px;color:var(--soft)}.hr-cert dd{margin:0}
.hr-log{list-style:none;margin:10px 0 0;padding:0;font-size:13.5px;color:var(--text2)}.hr-log li{padding:7px 0;border-bottom:1px solid rgba(var(--line),.08)}.hr-log time{font-weight:650;color:var(--ink);margin-right:8px}
.hr-split{display:grid;grid-template-columns:1.4fr 1fr;gap:20px;align-items:start}
@media(max-width:760px){.hr-split{grid-template-columns:1fr}}
@media(max-width:860px){.dgrid{grid-template-columns:1fr}.explain{position:static;order:-1}.dgrid>.dbar{order:-2}.phone{max-width:390px;width:100%;margin:0 auto}
 .tr-own{grid-template-columns:minmax(0,1fr)} .hr-two,.tr-demos{grid-template-columns:1fr}.hr-stats{grid-template-columns:1fr 1fr}.tr-parts li{grid-template-columns:1fr;gap:.4rem}}
"""



def date(iso: str, style: str = "short") -> str:
    """A date the browser writes out in the page's language."""
    return f'<time datetime="{iso}" data-f="{style}">{iso}</time>'


def demo_bar(t: dict, restart: bool) -> str:
    d = t["demo"]
    button = f'<button type="button" id="restart">{d["restart"]}</button>' if restart else ""
    return f'<div class="dbar" role="status"><span class="tag-demo">{d["bar_label"]}</span><span>{d["bar_text"]} {d["company_note"]}</span>{button}</div>'


def soon(t: dict, label: str, tag: str = "button", cls: str = "") -> str:
    d = t["demo"]
    c = f' class="{cls}"' if cls else ""
    if tag == "button":
        return f'<button type="button"{c} aria-disabled="true" title="{d["soon_title"]}">{label}<span class="soon">{d["soon"]}</span></button>'
    return f'<span{c} aria-disabled="true" title="{d["soon_title"]}">{label}<span class="soon">{d["soon"]}</span></span>'


# ---------------------------------------------------------------- the program page

def page_main(lang: str) -> str:
    t, p = TEXT[lang], TEXT[lang]["page"]
    biz = BUSINESS[lang]
    facts = "\n".join(f'    <div><dt>{k}</dt><dd>{v}{f"<small>{s}</small>" if s else ""}</dd></div>' for k, v, s in p["facts"])
    privacy = "\n".join(f"    <div><h3>{h}</h3><p>{x}</p></div>" for h, x in p["privacy"])
    parts = "\n".join(f"    <li><div><h3>{h}</h3><small>{n}</small></div><p>{x}</p></li>" for h, n, x in p["parts"])
    steps = "\n".join(f"    <li><h3>{h}</h3><p>{x}</p></li>" for h, x in p["steps"])
    faq = "\n".join(f"    <details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    own = "\n".join(f"    <li><h3>{h}</h3><p>{x}</p></li>" for h, x in p["own"])
    return f"""<main id="top">
<div class="hero"><div class="wrap">
  <h1>{p["h1"]}</h1>
  <div class="split">
  <div class="lead">
  <p class="sub">{p["sub"]}</p>
  <div class="act"><a class="pill" href="#demo">{p["try_learner"]}</a><p class="hint">{p["cta_hint"].replace("{business}", biz)}</p></div>
  </div>
  <dl class="facts">
{facts}
  </dl>
  </div>
</div></div>

<section class="on-dark signal" id="privacy"><div class="wrap">
  <div class="head"><div><p class="kicker">{p["privacy_kicker"]}</p>
  <h2>{p["privacy_h2"]}</h2></div>
  <p class="sub">{p["privacy_sub"]}</p></div>
  <div class="three">
{privacy}
  </div>
  <p class="tr-note"><b>{p["note_b"]}</b> {p["note"]}</p>
  <div style="height:clamp(3rem,6vw,5rem)"></div>
</div></section>

<section id="lessons"><div class="wrap side">
  <h2>{p["lessons_h2"]}</h2>
  <div>
  <p class="sub" style="margin-top:0">{p["lessons_sub"]}</p>
  <ol class="tr-parts">
{parts}
  </ol>
  <div class="tr-skeptic"><h3>{p["skeptics_h3"]}</h3><p>{p["skeptics"]}</p></div>
  </div>
</div></section>

<section id="own"><div class="wrap side">
  <div><p class="kicker"><span class="tag-demo">{p["own_tag"]}</span></p><h2>{p["own_h2"]}</h2></div>
  <div>
  <p class="sub" style="margin-top:0">{p["own_sub"]}</p>
  <ul class="tr-own">
{own}
  </ul>
  <div class="tr-skeptic"><h3>{p["own_box_h3"]}</h3><p>{p["own_box"]}</p></div>
  </div>
</div></section>

<section class="how" id="how"><div class="wrap side">
  <h2>{p["how_h2"]}</h2>
  <ol class="steps">
{steps}
  </ol>
</div><div class="wrap">
  <p class="said">{p["said"]}</p>
</div></section>

<section class="tiles-bg" id="demo"><div class="wrap">
  <div class="head"><div><p class="kicker"><span class="tag-demo">{p["demo_kicker"]}</span></p><h2>{p["demo_h2"]}</h2></div><p class="sub">{p["demo_sub"]}</p></div>
  <div class="tr-demos">
    <div><h3>{p["demo_learner_h3"]}</h3><p>{p["demo_learner_p"]}</p><a class="pill" href="{file("learner", lang)}">{p["try_learner"]} ›</a><p class="hint" style="margin-top:.9rem"><a class="more" href="{file("learner", lang)}#lesson-6">{p["demo_lesson"]} ›</a></p></div>
    <div><h3>{p["demo_hr_h3"]}</h3><p>{p["demo_hr_p"]}</p><a class="pill" href="{file("hr", lang)}">{p["try_hr"]} ›</a></div>
  </div>
</div></section>

<section id="questions"><div class="wrap side">
  <h2>{p["q_h2"]}</h2>
  <div class="faq">
{faq}
  </div>
</div></section>

<section class="on-dark" id="contact"><div class="wrap center">
  <h2>{p["c_h2"]}</h2>
  <p class="sub" style="margin-left:auto;margin-right:auto">{p["c_sub"]}</p>
  <p style="margin:2rem 0 0"><a class="pill" href="{biz}#contact">{p["cta"]}</a></p>
  <p class="hint" style="margin-top:1rem"><a class="more" href="training-llms.txt">{p["llms_link"]} ›</a></p>
</div></section>
</main>"""


# ---------------------------------------------------------------- the learner demo

LEARNER_JS = r"""
(function(){
var S=__S__, L=S.lang, D=S.demo, T=S.learner;
var app=document.getElementById("app"), ex=document.getElementById("explain");
var RABBIT=__RABBIT__;
var ORDER=["join","code","intro","plan","video","question","done"];
var NAMES=[["amber-river-17","jade-falcon-42","slate-heron-63","coral-meadow-28","ivory-cedar-51"],["copper-fjord-34","silver-birch-76","ochre-lark-19","teal-glacier-85","mint-valley-47"]];
var LEN=160, st, timer;
function fresh(){st={screen:"join",set:0,picked:1,pos:0,max:0,playing:false,warn:false,msg:"",q:null,res:null,tries:0};}
function day(n){var d=new Date(Date.UTC(2027,0,4)),k=1;while(k<n){d.setUTCDate(d.getUTCDate()+1);var w=d.getUTCDay();if(w>0&&w<6)k++;}return d;}
function fmt(d,y){return new Intl.DateTimeFormat(L,{weekday:"short",day:"numeric",month:"short",year:y?"numeric":undefined,timeZone:"UTC"}).format(d);}
var FINISH=fmt(new Date(Date.UTC(2027,1,8)),true);
function f(s,o){return s.replace(/\{(\w+)\}/g,function(m,k){return o&&k in o?o[k]:m;});}
function user(){return NAMES[st.set][st.picked];}
function soon(label){return '<button type="button" class="a-btn ghost" aria-disabled="true" title="'+D.soon_title+'">'+label+'<span class="soon">'+D.soon+'</span></button>';}
function head(){return '<div class="a-head">'+RABBIT+'<b>'+D.company+' <span>'+D.training+'</span></b></div>';}
function steps(n){var h='<div class="a-steps" aria-hidden="true">';for(var i=1;i<=5;i++)h+='<i class="'+(i<=n?"on":"")+'"></i>';return h+'</div>';}
function lessonTop(n){return '<div class="a-top" style="padding-top:12px"><div class="a-meta" style="margin:0"><button type="button" data-go="plan" style="background:none;border:0;padding:0;color:var(--navy);font:600 13.5px var(--sans);cursor:pointer">‹ '+T.back_plan+'</button><span>'+f(T.step_of,{n:n})+'</span></div>'+steps(n)+'<p class="a-kick">'+f(T.lesson_of,{n:6})+'</p><h1 class="a-h1" style="font-size:25px">'+D.lesson_titles[5]+'</h1></div>';}
var screens={
join:function(){var names=NAMES[st.set].map(function(n,i){return '<button type="button" data-pick="'+i+'" aria-pressed="'+(i===st.picked)+'">'+n+'</button>';}).join("");
 return head()+'<div class="a-top"><p class="a-kick">'+f(T.join_kicker,{course:D.course})+'</p><h1 class="a-h1">'+T.join_h1+'</h1><p class="a-p">'+T.join_p+'</p></div>'+
 '<div class="a-body"><fieldset class="a-opts" style="margin:0"><legend>'+T.choose+'</legend><div class="a-names">'+names+'<button type="button" class="more" data-act="more">'+T.five_more+'</button></div></fieldset>'+
 '<label class="a-field">'+T.password+'<input type="password" autocomplete="new-password" placeholder="'+T.password_ph+'"></label>'+
 '<label class="a-field">'+T.department+'<select>'+T.departments.map(function(d){return '<option>'+d+'</option>';}).join("")+'</select></label>'+
 '<p class="a-small" style="margin-top:12px">'+T.join_privacy+'</p></div>'+
 '<div class="a-foot"><button type="button" class="a-btn" data-go="code">'+T.create+'</button><button type="button" class="a-btn ghost" data-go="signin">'+T.have_username+'</button></div>';},
code:function(){return head()+'<div class="a-top"><p class="a-kick">'+f(T.join_kicker,{course:D.course})+'</p><p class="a-p" style="margin-top:14px">'+T.code_label+'</p><p class="a-big">'+user()+'</p><p class="a-p" style="margin-top:4px">'+T.code_write+'</p></div>'+
 '<div class="a-body"><div class="a-box"><p class="a-small">'+T.recovery_label+'</p><p class="a-code">WQ7M-3KDP-H9TA</p><p class="a-small">'+T.recovery_p+'</p></div></div>'+
 '<div class="a-foot"><button type="button" class="a-btn" data-go="intro">'+T.code_next+'</button></div>';},
signin:function(){return head()+'<div class="a-top"><p class="a-kick">'+D.course+'</p><h1 class="a-h1">'+T.signin_h1+'</h1></div>'+
 '<div class="a-body"><label class="a-field">'+T.username+'<input type="text" autocomplete="off" placeholder="'+T.username_ph+'"></label><label class="a-field">'+T.password_short+'<input type="password" autocomplete="off"></label>'+
 '<p class="a-small" style="margin-top:14px">'+T.signin_note+'</p></div>'+
 '<div class="a-foot"><button type="button" class="a-btn" data-act="signin">'+T.signin_btn+'</button>'+soon(T.forgot)+'<button type="button" class="a-btn ghost" data-go="join">'+T.have_link+'</button></div>';},
intro:function(){return head()+'<div class="a-top"><p class="a-kick">'+f(T.welcome,{user:user()})+'</p><h1 class="a-h1">'+T.intro_h1+'</h1><p class="a-p">'+T.intro_p+'</p></div>'+
 '<div class="a-body"><dl class="a-dl"><div><dt>'+T.f_lessons+'</dt><dd>'+T.f_lessons_v+'</dd></div><div><dt>'+T.f_pace+'</dt><dd>'+T.f_pace_v+'</dd></div><div><dt>'+T.f_finish+'</dt><dd>'+FINISH+'</dd></div></dl>'+
 '<p class="a-h2">'+T.how+'</p><ol class="a-ol">'+T.how_steps.map(function(s,i){return '<li><span>'+(i+1)+'</span><span>'+s+'</span></li>';}).join("")+'</ol></div>'+
 '<div class="a-foot">'+soon(T.calendar)+'<p class="a-small">'+T.intro_privacy+'</p><button type="button" class="a-btn" data-go="plan">'+T.to_plan+'</button></div>';},
plan:function(){var done=st.screen==="plan"&&st.res==="right"?6:5, bars="", rows="";
 for(var n=1;n<=21;n++){var c=n<=done?"d":n===done+1?"t":"";bars+='<i class="'+(c==="t"?"t":c)+'"></i>';
  rows+='<li class="'+c+'"><span class="n">'+n+'</span><span>'+D.lesson_titles[n-1]+'</span><span class="r">'+(c==="d"?"":c==="t"?(n===6?T.today:fmt(day(n))):fmt(day(n)))+'</span></li>';}
 var next=done+1;
 return '<div class="a-top" style="padding-top:18px"><p class="a-kick" style="margin:0">'+user()+' · '+D.course+'</p><h1 class="a-h1">'+T.plan_h1+'</h1><div class="a-meta"><span>'+f(T.plan_done,{done:done})+'</span><span>'+f(T.plan_finish,{date:FINISH})+'</span></div><div class="a-bars" aria-hidden="true">'+bars+'</div></div>'+
 '<div class="a-body" style="padding-top:8px"><ol class="a-plan">'+rows+'</ol></div>'+
 '<div class="a-foot">'+(next===6?'<button type="button" class="a-btn" data-go="video">'+f(T.start_lesson,{n:6})+'</button>':'<button type="button" class="a-btn" disabled>'+f(T.start_lesson,{n:next})+' · '+fmt(day(next))+'</button>')+'</div>';},
video:function(){var ended=st.max>=LEN;
 return lessonTop(1)+'<div class="a-body"><div class="a-video"><div class="a-screen"><span class="tv"></span><span class="tick" id="tick"></span>'+
 '<button type="button" class="a-play" id="play" aria-label="'+T.play+'"></button></div>'+
 '<div class="a-ctrl"><div class="a-track"><span class="bg"></span><span class="w" id="w"></span><span class="p" id="p"></span><input type="range" min="0" max="'+LEN+'" step="1" value="'+st.pos+'" id="scrub" aria-label="'+T.video_pos+'"></div>'+
 '<div class="a-time"><span id="time"></span><span>'+T.speed+'</span></div></div></div>'+
 '<p class="a-msg" id="msg" role="status"></p><details class="a-details"><summary>'+T.transcript+'</summary><p>'+T.transcript_p+'</p></details></div>'+
 '<div class="a-foot" id="vfoot"></div>';},
question:function(){var right=st.res==="right";
 var opts=T.q_options.map(function(o,i){return '<button type="button" data-q="'+i+'" aria-pressed="'+(st.q===i)+'"><i></i><span>'+o+'</span></button>';}).join("");
 var fb=st.res==="wrong"?'<div class="a-fb bad"><b>'+T.wrong_h+'</b><p>'+T.wrong_p+'</p><button type="button" data-go="video">'+T.watch_again+'</button></div>':right?'<div class="a-fb ok"><b>'+T.right_h+'</b><p>'+T.right_p+'</p></div>':"";
 return lessonTop(2)+'<div class="a-body" style="padding-top:4px"><p class="a-kick">'+T.q_kicker+'</p><p style="font-weight:650;font-size:17px;margin:4px 0 0;line-height:1.35">'+T.q_h1+'</p>'+
 '<fieldset class="a-opts"><legend>'+T.q_pick+'</legend>'+opts+'</fieldset>'+fb+'</div>'+
 '<div class="a-foot"><p class="a-small">'+(st.tries?f(T.attempts_n,{n:st.tries}):T.attempts_0)+'</p>'+
 (right?'<button type="button" class="a-btn" data-go="done">'+T.continue+'</button>':'<button type="button" class="a-btn" data-act="check"'+(st.q===null?" disabled":"")+'>'+T.check+'</button>')+'</div>';},
done:function(){return head()+'<div class="a-top"><p class="a-kick">'+f(T.lesson_of,{n:6})+'</p><h1 class="a-h1">'+T.done_h1+'</h1><p class="a-p">'+f(T.done_p,{n:7})+'</p></div>'+
 '<div class="a-body"><dl class="a-dl"><div><dt>'+T.f_finish+'</dt><dd>'+FINISH+'</dd></div></dl></div>'+
 '<div class="a-foot">'+soon(T.certificate)+'<button type="button" class="a-btn" data-act="toplan">'+T.back_plan+'</button></div>';}
};
function explain(){var k=st.screen, e=T.explain[k], i=ORDER.indexOf(k==="signin"?"join":k), all=ORDER.length, left;
 if(k==="plan"&&st.res==="right")i=all-1;
 left=all-1-i;
 document.getElementById("dsteps").innerHTML='<p><b>'+f(T.demo_step,{n:i+1,all:all})+'</b><span>'+(left>1?f(T.demo_left,{n:left}):left?T.demo_left_1:T.demo_last)+'</span></p><div aria-hidden="true">'+ORDER.map(function(s,j){return '<i class="'+(j<=i?"on":"")+'"></i>';}).join("")+'</div>';
 ex.innerHTML='<span class="tag-demo">'+D.bar_label+'</span><h2>'+e[0]+'</h2><p>'+e[1]+'</p>';}
function render(){app.innerHTML=screens[st.screen]();explain();if(st.screen==="video")paint();}
function go(s){if(s!=="video")stop();st.screen=s;if(s==="video"){st.msg="";st.warn=false;}render();app.scrollTop=0;
 var r=app.getBoundingClientRect();if(r.top<110)window.scrollTo({top:window.scrollY+r.top-130,behavior:"smooth"});}
function mmss(t){return Math.floor(t/60)+":"+String(t%60).padStart(2,"0");}
function paint(){var ended=st.max>=LEN, el=function(id){return document.getElementById(id);};
 if(!el("p"))return;
 el("p").style.width=(st.pos/LEN*100)+"%";el("w").style.width=(st.max/LEN*100)+"%";el("scrub").value=st.pos;
 el("tick").style.left=(96+Math.round(st.pos/LEN*110))+"px";el("time").textContent=mmss(st.pos)+" / "+mmss(LEN);
 el("play").innerHTML=st.playing?'<svg viewBox="0 0 24 24"><rect x="6" y="5" width="4" height="14" fill="#1c1204"/><rect x="14" y="5" width="4" height="14" fill="#1c1204"/></svg>':'<svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="#1c1204"/></svg>';
 el("play").setAttribute("aria-label",st.playing?T.pause:T.play);el("play").style.opacity=st.playing?.4:1;
 el("msg").textContent=st.msg;el("msg").className="a-msg"+(st.warn?" warn":"");
 el("vfoot").innerHTML=ended?'<button type="button" class="a-btn" data-go="question">'+T.continue+'</button>':'<button type="button" class="a-btn" disabled>'+T.continue_wait+'</button>';}
function stop(){st&&(st.playing=false);clearInterval(timer);timer=null;}
function play(){if(st.pos>=LEN)st.pos=0;st.playing=true;clearInterval(timer);
 timer=setInterval(function(){st.pos=Math.min(LEN,st.pos+2);st.max=Math.max(st.max,st.pos);
  if(st.pos>=LEN){stop();st.msg=T.watched;st.warn=false;}paint();},250);paint();}
app.addEventListener("click",function(e){var b=e.target.closest("button");if(!b||b.getAttribute("aria-disabled")==="true"||b.disabled)return;
 if(b.dataset.go){go(b.dataset.go);return;}
 if(b.dataset.pick){st.picked=+b.dataset.pick;render();return;}
 if(b.dataset.q){if(st.res!=="right"){st.q=+b.dataset.q;st.res=null;render();}return;}
 var a=b.dataset.act;
 if(a==="more"){st.set=1-st.set;st.picked=0;render();}
 else if(a==="signin"){st.set=0;st.picked=1;go("intro");}
 else if(a==="check"){if(st.q===null)return;st.tries++;st.res=st.q===T.q_right?"right":"wrong";render();}
 else if(a==="toplan"){go("plan");}
 else if(b.id==="play"){st.playing?(stop(),paint()):play();}});
app.addEventListener("input",function(e){if(e.target.id!=="scrub")return;var v=+e.target.value;
 if(st.max>=LEN||v<=st.max+1){st.pos=v;st.warn=false;st.msg=st.max>=LEN?T.watched:"";}else{st.warn=true;st.msg=T.no_skip;}paint();});
document.getElementById("restart").addEventListener("click",function(){stop();fresh();render();});
fresh();if(location.hash==="#lesson-6")st.screen="video";render();
window.addEventListener("hashchange",function(){if(location.hash==="#lesson-6")go("video");});
})();
"""


def learner_main(lang: str) -> str:
    t = TEXT[lang]
    x = t["learner"]
    return f"""<main id="top">
<div class="dhero"><div class="wrap">
  <h1>{x["h1"]}</h1>
  <p>{x["sub"]}</p>
</div></div>
<div class="wrap">
  <div class="dsteps" id="dsteps" role="status"></div>
  <div class="dgrid">
    {demo_bar(t, True)}
    <div class="phone" id="app" aria-live="polite"></div>
    <aside class="explain" id="explain"></aside>
  </div>
  <p class="switch" style="margin:-2rem 0 clamp(3rem,7vw,5rem)"><a class="pill quiet" href="{file("hr", lang)}">{x["other"]} ›</a> <a class="pill quiet" href="{file("page", lang)}">{t["page"]["back"]}</a></p>
</div>
</main>"""


# ---------------------------------------------------------------- the HR demo

ROWS = [  # username, how joined, department index, status, lessons done, last active
    ("jade-falcon-42", "link", 0, "ok", 7, ("today", "08:14")),
    ("amber-river-17", "link", 1, "ok", 6, ("yesterday",)),
    ("slate-heron-63", "list_changed", 4, "behind", 4, ("date", "2027-01-06")),
    ("coral-meadow-28", "link", 2, "ok", 7, ("today", "07:52")),
    ("ivory-cedar-51", "list_start", 4, "none", 0, ("never",)),
    ("copper-fjord-34", "link", 0, "ok", 6, ("yesterday",)),
    ("silver-birch-76", "link", 1, "behind", 3, ("date", "2027-01-05")),
    ("ochre-lark-19", "list_start", 4, "none", 0, ("never",)),
    ("teal-glacier-85", "link", 2, "ok", 7, ("today", "09:03")),
    ("mint-valley-47", "link", 3, "ok", 6, ("yesterday",)),
]

HR_JS = r"""
(function(){
var S=__S__, H=S.hr, D=S.demo, $=function(id){return document.getElementById(id);};
var COLOURS=["amber","azure","coral","copper","ivory","jade","mint","ochre","pearl","silver","slate","teal"];
var NATURE=["birch","brook","cedar","dune","falcon","fern","fjord","glacier","heron","lark","meadow","river","willow"];
var used={}, linkOn=true, start=12, onHTML=$("linkinfo").innerHTML;
[].forEach.call(document.querySelectorAll("#rows td:first-child"),function(td){used[td.textContent]=1;});
function pick(a){return a[Math.floor(Math.random()*a.length)];}
function name(){var n;do{n=pick(COLOURS)+"-"+pick(NATURE)+"-"+(10+Math.floor(Math.random()*90));}while(used[n]);used[n]=1;return n;}
function say(t){$("say").textContent=t;}
$("newcode").addEventListener("click",function(){var A="ABCDEFGHJKLMNPQRSTUVWXYZ23456789",c="";for(var i=0;i<6;i++)c+=A[Math.floor(Math.random()*A.length)];
 c=c.slice(0,3)+"-"+c.slice(3);$("code").textContent=c;say(H.code_changed);});
$("toggle").addEventListener("click",function(){linkOn=!linkOn;$("chip").textContent=linkOn?H.on:H.off;$("chip").className="hr-chip"+(linkOn?"":" off");
 this.textContent=linkOn?H.switch_off:H.switch_on;$("linkinfo").innerHTML=linkOn?onHTML:H.link_off;say("");});
function add(){var tb=$("rows"),k=3;for(var i=0;i<k;i++){var tr=document.createElement("tr");tr.className="new";
 tr.innerHTML="<td>"+name()+"</td><td>"+H.joined_list_start+"</td><td>"+S.learner.departments[4]+"</td><td><span class='st none'>"+H.status.none+"</span></td><td><span class='meter'><i style='width:0'></i></span>0 / 21</td><td>"+H.never+"</td>";
 tb.insertBefore(tr,tb.firstChild);}start+=k;[].forEach.call(document.querySelectorAll(".listn"),function(e){e.textContent=H.list_n.replace("{n}",start);});
 say(H.added.replace("{n}",k));}
[].forEach.call(document.querySelectorAll("[data-add]"),function(b){b.addEventListener("click",add);});
$("csv").addEventListener("click",function(){var lines=[H.cols.join(";")];
 [].forEach.call(document.querySelectorAll("#rows tr"),function(tr){lines.push([].map.call(tr.cells,function(td){return td.textContent.trim();}).join(";"));});
 var a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["﻿"+lines.join("\r\n")],{type:"text/csv"}));a.download="demo-access-list.csv";a.click();setTimeout(function(){URL.revokeObjectURL(a.href);},1000);});
// ---- certificate check, reports and log (demo: everything stays in this page)
var L=S.lang, T=S.demo, TODAY="2027-01-12", START="2027-01-04";
var CERTS={"amber-heron-23":["M4T9KX","2026-11-02"],"pearl-willow-58":["Q2H7ZD","2026-10-30"],"teal-dune-12":["B8N3RW","2026-11-03"]};
var SAMPLES=[["amber-heron-23","M4T-9KX"],["pearl-willow-58","q2h 7zd"],["jade-falcon-42",""],["teal-dune-12","B8N-3RX"]], si=0, fails={};
function fmt(iso,style){return new Date(iso+"T12:00:00").toLocaleDateString(L,style==="long"?{day:"numeric",month:"long",year:"numeric"}:{day:"numeric",month:"short",year:"numeric"});}
function now(){return new Date().toLocaleTimeString(L,{hour:"2-digit",minute:"2-digit"});}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function workdays(){var d=new Date(START+"T12:00:00"),out=[];while(out.length<21){var w=d.getDay();if(w>0&&w<6)out.push(d.toISOString().slice(0,10));d.setDate(d.getDate()+1);}return out;}
var DAYS=workdays();
function rows(){return [].map.call(document.querySelectorAll("#rows tr"),function(tr){var c=tr.cells,st=c[3].querySelector(".st");
 return {user:c[0].textContent.trim(),joined:c[1].textContent.trim(),dept:c[2].textContent.trim(),status:st.className.replace("st ",""),statusText:st.textContent,n:parseInt(c[4].textContent,10)||0};});}
function log(text){var li=document.createElement("li"),tm=document.createElement("time");tm.textContent=now();li.appendChild(tm);li.appendChild(document.createTextNode(text));
 var ul=$("log"),none=$("lognone");if(none)none.remove();ul.insertBefore(li,ul.firstChild);}
function download(name,lines){var a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["﻿"+lines.join("\r\n")],{type:"text/csv"}));a.download=name;a.click();setTimeout(function(){URL.revokeObjectURL(a.href);},1000);}
function csvline(a){return a.map(function(v){v=String(v);return /[;"\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v;}).join(";");}

function check(userRaw,codeRaw){
 var user=userRaw.trim().toLowerCase().replace(/[\s_]+/g,"-"), code=codeRaw.toUpperCase().replace(/[^A-Z0-9]/g,"");
 if(!user)return null;
 var cur=rows().filter(function(r){return r.user===user;})[0];
 if(cur)return {user:user,cls:"behind",text:H.r_open.replace("{n}",cur.n)};
 if(!code)return null;
 if(!CERTS[user])return {user:user,cls:"none",text:H.r_unknown};
 if((fails[user]||0)>=5)return {user:user,cls:"none",text:H.r_blocked};
 if(CERTS[user][0]!==code){fails[user]=(fails[user]||0)+1;return {user:user,cls:"none",text:H.r_wrong};}
 return {user:user,cls:"ok",text:H.r_valid.replace("{date}",fmt(CERTS[user][1],"long"))};}
$("certform").addEventListener("submit",function(e){e.preventDefault();var r=check($("cuser").value,$("ccode").value);
 if(!r){$("csay").textContent=H.r_empty;return;}$("csay").textContent="";
 var tr=document.createElement("tr");tr.className="new";tr.innerHTML="<td>"+esc(r.user)+"</td><td><span class='st "+r.cls+"'>"+esc(r.text)+"</span></td><td>"+now()+"</td>";
 $("ctable").hidden=false;$("crows").insertBefore(tr,$("crows").firstChild);
 log(H.log_check.replace("{user}",r.user).replace("{result}",r.text));});
$("cfill").addEventListener("click",function(){var s=SAMPLES[si++%SAMPLES.length];$("cuser").value=s[0];$("ccode").value=s[1];$("ccode").focus();});

function counts(rs){var c={ok:0,behind:0,none:0};rs.forEach(function(r){c[r.status]++;});
 return H.rep_counts.replace("{ok}",c.ok).replace("{behind}",c.behind).replace("{none}",c.none);}
var HASH="7c41e09a 5f3b2d68 b1e0c4f7 92ad3e15";
$("repcsv").addEventListener("click",function(){var rs=rows(),head=H.rep_cols.slice();
 for(var i=1;i<=21;i++)head.push(H.rep_lesson.replace("{n}",i));
 var lines=[csvline([H.rep_title+" · "+T.company+" · "+T.course]),csvline([H.rep_group.replace("{date}",START).replace("{n}",rs.length)]),csvline([H.rep_created.replace("{date}",TODAY)]),"",csvline(head)];
 rs.forEach(function(r){var a=[r.user,r.dept,r.joined,r.statusText,H.rep_not_yet,r.n+" / 21"];for(var i=0;i<21;i++)a.push(i<r.n?DAYS[i]:"");lines.push(csvline(a));});
 lines.push("",csvline([H.rep_checksum.replace("{hash}",HASH)]),csvline([H.rep_demo]));download("demo-progress-report.csv",lines);});
$("reppdf").addEventListener("click",function(){var rs=rows();
 var body="<table><thead><tr>"+H.rep_cols.map(function(c){return "<th>"+esc(c)+"</th>";}).join("")+"</tr></thead><tbody>"+
  rs.map(function(r){return "<tr><td class=m>"+esc(r.user)+"</td><td>"+esc(r.dept)+"</td><td>"+esc(r.joined)+"</td><td>"+esc(r.statusText)+"</td><td>"+esc(H.rep_not_yet)+"</td><td>"+r.n+" / 21</td></tr>";}).join("")+"</tbody></table>";
 var html="<!doctype html><html lang='"+L+"'><head><meta charset='utf-8'><title>"+esc(H.rep_title)+"</title><style>body{font:11pt/1.4 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#0b2540;margin:18mm}h1{font-size:18pt;margin:0}p{margin:4px 0}"+
  "table{width:100%;border-collapse:collapse;margin-top:14px;font-size:9.5pt}th{text-align:left;border-bottom:1px solid #0b2540;padding:5px}td{border-bottom:1px solid #ccd5dd;padding:5px}.m{font-family:Menlo,monospace}small{color:#4a5d70}.k{font-weight:700}</style></head><body>"+
  "<p><small>"+esc(T.company)+"</small></p><h1>"+esc(H.rep_title)+": "+esc(T.course)+"</h1><p>"+esc(H.rep_group.replace("{date}",fmt(START,"long")).replace("{n}",rs.length))+" · "+esc(H.rep_created.replace("{date}",fmt(TODAY,"long")))+"</p>"+
  "<p class=k>"+esc(counts(rs))+"</p>"+body+"<p style='margin-top:14px'><small>"+esc(H.rep_checksum.replace("{hash}",HASH))+"</small></p><p><small>"+esc(H.rep_demo)+"</small></p></body></html>";
 var f=document.createElement("iframe");f.style.cssText="position:fixed;width:0;height:0;border:0;right:0;bottom:0";f.setAttribute("aria-hidden","true");document.body.appendChild(f);
 var w=f.contentWindow;w.document.open();w.document.write(html);w.document.close();
 setTimeout(function(){w.focus();w.print();setTimeout(function(){f.remove();},60000);},250);});

function fillWho(){var sel=$("dwho"),keep=sel.value;sel.innerHTML="<option value=''>"+esc(H.detail_all)+"</option>"+rows().map(function(r){return "<option>"+esc(r.user)+"</option>";}).join("");sel.value=keep;}
fillWho();[].forEach.call(document.querySelectorAll("[data-add]"),function(b){b.addEventListener("click",fillWho);});
function attempts(user,i){var h=0;for(var k=0;k<user.length;k++)h=(h*31+user.charCodeAt(k))%997;return (h+i*7)%5===0?2:1;}
$("detform").addEventListener("submit",function(e){e.preventDefault();var reason=$("dreason").value.trim(),who=$("dwho").value;
 if(!reason){$("rsay").textContent=H.detail_need;$("dreason").focus();return;}
 var rs=rows().filter(function(r){return !who||r.user===who;}),t=now();
 var lines=[csvline([H.det_title+" · "+T.company+" · "+T.course]),csvline([H.det_head.replace("{time}",fmt(TODAY,"short")+" "+t).replace("{reason}",reason)]),"",csvline(H.det_cols)];
 rs.forEach(function(r){for(var i=1;i<=r.n;i++)lines.push(csvline([r.user,i+" · "+T.lesson_titles[i-1],i===1?H.det_l1:i===6?H.det_l6:H.det_right,attempts(r.user,i)]));});
 lines.push("",csvline([H.rep_demo]));download("demo-detailed-report.csv",lines);
 log(H.log_detail.replace("{who}",who||H.detail_all).replace("{reason}",reason));$("rsay").textContent=H.detail_done;$("dreason").value="";});
})();
"""


def hr_main(lang: str) -> str:
    t = TEXT[lang]
    h, x, d = t["hr"], t["learner"], t["demo"]
    nav = (f'<a class="on" href="#ov">{h["nav"][0]}</a><a href="#ro">{h["nav"][1]}</a><a href="#ac">{h["nav"][2]}</a>'
           + f'<a href="#ce">{h["nav"][3]}</a><a href="#re">{h["nav"][4]}</a>')
    stats = "".join(f'<div><b>{n}</b><span>{a}</span><small>{s.replace("{date}", date("2027-02-01"))}</small></div>' for n, a, s in h["stats"])
    joined = {"link": h["joined_link"], "list_changed": h["joined_list_changed"], "list_start": h["joined_list_start"]}

    def last(v):
        if v[0] == "today":
            return h["today_time"].replace("{time}", v[1])
        if v[0] == "date":
            return date(v[1])
        return h[v[0]]
    rows = "\n".join(
        f'<tr><td>{u}</td><td>{joined[j]}</td><td>{x["departments"][dep]}</td><td><span class="st {s}">{h["status"][s]}</span></td>'
        f'<td><span class="meter"><i style="width:{n / 21 * 100:.0f}%"></i></span>{n} / 21</td><td>{last(a)}</td></tr>'
        for u, j, dep, s, n, a in ROWS)
    cols = "".join(f"<th>{c}</th>" for c in h["cols"])
    link_info = h["link_count"].replace("{date}", date("2027-02-01"))
    return f"""<main id="top">
<div class="dhero"><div class="wrap">
  <h1>{h["h1"]}</h1>
  <p>{h["sub"]}</p>
</div></div>
<div class="wrap" style="margin-bottom:clamp(3rem,7vw,5rem)">
  {demo_bar(t, False)}
  <div class="hrapp" style="margin-top:1rem">
    <div class="hr-head"><span class="who">{RABBIT.format(s=28)}{d["company"]} <span>{h["app_title"]}</span></span><nav class="hr-nav" aria-label="HR">{nav}</nav><span class="hr-url">acme.[your-domain]</span></div>
    <div class="hr-sum" id="ov">
      <p class="k">{h["cohort"].replace("{date}", date("2027-01-04", "long"))}</p>
      <h3>{d["course"]}</h3>
      <dl class="hr-facts"><div><dt>{h["learners"]}</dt><dd>50<small>{h["learners_s"]}</small></dd></div><div><dt>{h["today"]}</dt><dd>{h["today_v"]}</dd></div><div><dt>{h["deadline"]}</dt><dd>{date("2027-02-08", "long")}</dd></div></dl>
      <div class="hr-stats">{stats}</div>
    </div>
    <div class="hr-sec" id="ro">
      <h3>{h["rollout"]}</h3>
      <div class="hr-two">
        <div class="hr-card"><h4>{h["link_h"]} <span class="hr-chip" id="chip">{h["on"]}</span></h4><p>{h["link_p"]}</p>
          <div class="hr-link">acme.[your-domain]/join/<span id="code">K7Q-4MP</span></div>
          <p id="linkinfo">{link_info}</p>
          <div class="hr-btns">{soon(t, h["poster"])}<button type="button" id="newcode">{h["new_code"]}</button><button type="button" id="toggle">{h["switch_off"]}</button></div></div>
        <div class="hr-card"><h4>{h["list_h"]} <span class="hr-chip off listn">{h["list_n"].replace("{n}", "12")}</span></h4><p>{h["list_p"]}</p>
          <p><b>{h["list_dept"].replace("{n}", "12")}</b> · {h["list_start"]}</p>
          <div class="hr-btns">{soon(t, h["download_list"])}<button type="button" class="main" data-add>{h["add"]}</button></div></div>
      </div>
      <p class="hr-say" id="say" role="status"></p>
    </div>
    <div class="hr-sec" id="ac">
      <h3>{h["access_h"]}</h3>
      <p style="margin:0;max-width:52rem;color:var(--text2);font-size:14.5px">{h["access_p"]}</p>
      <div class="hr-btns">{soon(t, h["pdf"])}<button type="button" id="csv">{h["csv"]}</button><button type="button" data-add>{h["add"]}</button></div>
      <div class="hr-scroll"><table class="hr-table"><thead><tr>{cols}</tr></thead><tbody id="rows">
{rows}
      </tbody></table></div>
      <p class="a-small" style="margin-top:14px">{h["privacy_note"]}</p>
    </div>
    <div class="hr-sec" id="ce">
      <h3>{h["cert_h"]}</h3>
      <div class="hr-split"><div>
        <p style="margin:0;color:var(--text2);font-size:14.5px">{h["cert_p"]}</p>
        <form class="hr-form" id="certform" autocomplete="off"><input class="mono" id="cuser" placeholder="{h["cert_user"]}" aria-label="{h["cert_user"]}" spellcheck="false">
          <input class="mono code" id="ccode" placeholder="{h["cert_code"]}" aria-label="{h["cert_code"]}" spellcheck="false" maxlength="9">
          <button type="submit" class="main">{h["cert_btn"]}</button><button type="button" id="cfill">{h["cert_fill"]}</button></form>
        <p class="hr-say" id="csay" role="status"></p>
        <div class="hr-scroll"><table class="hr-table" id="ctable" hidden><thead><tr>{"".join(f"<th>{c}</th>" for c in h["cert_cols"])}</tr></thead><tbody id="crows"></tbody></table></div>
        <p class="a-small" style="margin-top:12px">{h["r_note"]}</p>
      </div>
      <div><p class="a-small" style="margin:0 0 8px">{h["cert_sample"]}</p>
        <div class="hr-cert">{RABBIT.format(s=26)}<div>{d["company"]}</div><div class="w">{h["cert_word"]}</div><div class="c">{d["course"]}</div>
          <div>{h["cert_done"].replace("{date}", date("2026-11-02", "long"))}</div>
          <dl><div><dt>{h["cert_user"]}</dt><dd class="m">amber-heron-23</dd></div><div><dt>{h["cert_code"]}</dt><dd class="m">M4T-9KX</dd></div></dl>
          <div class="n">{h["cert_name"]}:</div></div></div></div>
    </div>
    <div class="hr-sec" id="re">
      <h3>{h["rep_h"]}</h3>
      <p style="margin:0;max-width:52rem;color:var(--text2);font-size:14.5px">{h["rep_p"]}</p>
      <div class="hr-two" style="margin-top:14px">
        <div class="hr-card"><h4>{h["prog_h"]}</h4><p>{h["prog_p"]}</p>
          <div class="hr-btns"><button type="button" class="main" id="reppdf">{h["prog_pdf"]}</button><button type="button" id="repcsv">{h["prog_csv"]}</button></div></div>
        <div class="hr-card"><h4>{h["detail_h"]}</h4><p>{h["detail_p"]}</p>
          <form class="hr-form" id="detform" autocomplete="off"><select id="dwho" aria-label="{h["detail_who"]}"></select>
            <input class="wide" id="dreason" placeholder="{h["detail_reason"]}" aria-label="{h["detail_reason"]}" maxlength="200">
            <button type="submit">{h["detail_btn"]}</button></form></div>
      </div>
      <p class="hr-say" id="rsay" role="status"></p>
      <h4 style="margin:18px 0 0;font-size:1rem">{h["log_h"]}</h4>
      <p class="a-small" style="margin-top:4px">{h["log_p"]}</p>
      <ul class="hr-log" id="log"><li id="lognone">{h["log_empty"]}</li></ul>
    </div>
  </div>
  <p class="switch"><a class="pill quiet" href="{file("learner", lang)}">{h["other"]} ›</a> <a class="pill quiet" href="{file("page", lang)}">{t["page"]["back"]}</a></p>
</div>
</main>"""


DATES_JS = """<script>(function(){var L=document.documentElement.lang;[].forEach.call(document.querySelectorAll("time[data-f]"),function(t){
var p=t.getAttribute("datetime").split("-"),d=new Date(Date.UTC(+p[0],p[1]-1,+p[2])),o={weekday:"short",day:"numeric",month:"short",timeZone:"UTC"};
if(t.dataset.f==="long")o.year="numeric";t.textContent=new Intl.DateTimeFormat(L,o).format(d);});})();</script>"""


# ---------------------------------------------------------------- llms.txt (English)

def llms() -> str:
    p = TEXT["en"]["page"]
    priv = "\n".join(f"- {h}: {x}" for h, x in p["privacy"])
    parts = "\n".join(f"- {h} ({n}): {x.replace(' · ', ', ')}" for h, n, x in p["parts"])
    steps = "\n".join(f"- {h}: {x}" for h, x in p["steps"])
    faq = "\n".join(f"- {q} {a}" for q, a in p["faq"])
    own = "\n".join(f"- {h}: {x}" for h, x in p["own"])
    site = "https://www.plexconcert.com/"
    langs = ", ".join(f"[{TEXT[c]['menu_name']}]({site}{'' if c == 'en' else c + '/'}training/)" for c in LANGS)
    return f"""# Four weeks, 21 lessons: the AI training program for teams

> A four-week training program for companies by PlexConcert (Andreas): 21 lessons of about 10 minutes, one per working day, on focus and calm first and then on using AI the right way. Learners sign in with generated usernames such as jade-falcon-42, so the app stores no names or email addresses. Status: in preparation; the app is designed but not built yet, and first companies can start as a pilot. Price on request.

This file describes the training program in detail. The whole site, with team training and executive coaching: {site}llms.txt.

## Facts

- Format: 21 lessons, about 10 minutes each, about 3 hours in total; one lesson unlocks per working day, missed lessons stay open.
- Main goal: using AI the right way at work. Lessons 1 to 5 build attention and calm; rules and responsibility take two lessons.
- Attention checks: lessons alternate short parts and questions; a wrong answer is explained and answered again; videos cannot be skipped ahead.
- Written for skeptics too: {p["skeptics"]}
- Status: design and course outline finished, software in development. The demos show the planned behaviour with sample data; features marked "soon" in them do not work yet. The HR demo already shows the certificate check (username plus a short check code from the certificate), the progress report (PDF and CSV) and the detailed report with answers, which needs a reason and is logged.

## Data protection

{priv}
- {p["note"]}

## How it works

{steps}

## Lessons

{parts}

## Fitted to your company (concept)

{p["own_sub"]}

{own}
- {p["own_box_h3"]}: {p["own_box"]}

## Questions

{faq}

## Pages

- The program page: {langs}
- [Demo, learner side]({site}training/learner/) and [demo, HR side]({site}training/hr/), sample data only
- [PlexConcert]({site}): team training, executive coaching and this AI training program; request form
- [Contact channels and privacy]({site}privacy/)
"""


