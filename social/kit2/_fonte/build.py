import re, sys, os, html, asyncio
sys.path.insert(0, os.path.dirname(__file__))
from posts import POSTS
from playwright.async_api import async_playwright

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "out")
LOGO = {t: open(os.path.join(D, f"logo-{t}.svg")).read() for t in ("dark", "light")}
FONTS = "/usr/share/fonts/truetype/google-fonts/ofl"

def hl(t):
    t = html.escape(t)
    return re.sub(r"\[(.+?)\]", r'<span class="hl">\1</span>', t)

CSS = f"""
@font-face{{font-family:'AB';src:url('file://{FONTS}/archivoblack/ArchivoBlack-Regular.ttf')}}
@font-face{{font-family:'DM';src:url('file://{FONTS}/dmsans/DMSans[opsz,wght].ttf');font-weight:100 1000}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:'DM',sans-serif;position:relative;-webkit-font-smoothing:antialiased}}
.dark{{background:linear-gradient(150deg,#0A1633 0%,#0B2466 55%,#1743C4 120%);color:#fff}}
.light{{background:linear-gradient(160deg,#F4F7FD 0%,#E6EDF9 100%);color:#0B1428}}
.tex{{position:absolute;inset:0;pointer-events:none;
  background-image:repeating-linear-gradient(-32deg,transparent 0 13px,rgba(141,178,255,.07) 13px 14.4px),
                   repeating-linear-gradient(58deg,transparent 0 13px,rgba(34,211,255,.045) 13px 14px)}}
.light .tex{{background-image:repeating-linear-gradient(-32deg,transparent 0 13px,rgba(31,86,240,.05) 13px 14.4px),
                   repeating-linear-gradient(58deg,transparent 0 13px,rgba(31,86,240,.03) 13px 14px)}}
.glow{{position:absolute;width:900px;height:900px;border-radius:50%;right:-380px;top:-380px;
  background:radial-gradient(circle,rgba(61,123,255,.35),transparent 65%)}}
.light .glow{{background:radial-gradient(circle,rgba(61,123,255,.16),transparent 65%)}}
.wrap{{position:absolute;inset:0;padding:84px 84px 72px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center;height:64px}}
.top svg{{height:58px;width:auto}}
.pg{{font-weight:700;font-size:28px;opacity:.75}}
.pill-o{{border:2px solid rgba(31,86,240,.25);background:#fff;color:#0B1428;border-radius:40px;padding:14px 28px;font-weight:700;font-size:27px}}
.dark .pill-o{{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.25);color:#fff}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center}}
.eyebrow{{font-weight:700;font-size:31px;color:#22D3FF;margin-bottom:26px}}
.light .eyebrow{{color:#1F56F0}}
h1{{font-family:'AB';font-weight:400;font-size:96px;line-height:1.02;letter-spacing:-.025em}}
h1.m{{font-size:84px}} h1.s{{font-size:72px}}
.hl{{color:#8DB2FF}} .light .hl{{color:#1F56F0}}
.sub{{font-size:36px;line-height:1.38;margin-top:34px;color:#C9D4EA;max-width:880px}}
.light .sub{{color:#53607A}}
.bot{{display:flex;justify-content:space-between;align-items:center;height:64px}}
.handle{{font-weight:600;font-size:29px;opacity:.8}}
.cta{{background:#1F56F0;color:#fff;border-radius:40px;padding:17px 32px;font-weight:800;font-size:29px;box-shadow:0 10px 30px rgba(31,86,240,.35)}}
.dark .cta{{background:#fff;color:#1743C4;box-shadow:none}}
.note{{position:absolute;right:84px;top:160px;font-size:21px;opacity:.55}}
/* step */
.num{{font-family:'AB';font-size:300px;line-height:.8;color:transparent;-webkit-text-stroke:4px #1F56F0;opacity:.9;margin-bottom:40px}}
.dark .num{{-webkit-text-stroke-color:#3D7BFF}}
.step h2{{font-family:'AB';font-weight:400;font-size:76px;line-height:1.05;letter-spacing:-.02em;margin-bottom:30px}}
.step p{{font-size:38px;line-height:1.42;color:#3A4660;max-width:860px}}
.dark .step p{{color:#C9D4EA}}
.tip{{margin-top:44px;display:inline-flex;align-items:center;gap:14px;background:#fff;border-radius:40px;padding:14px 26px;font-weight:700;font-size:27px;color:#1F56F0;align-self:flex-start;box-shadow:0 6px 20px rgba(11,20,40,.06)}}
.tip svg{{width:28px;height:28px}}
/* card */
.card{{background:#fff;border-radius:30px;padding:34px 38px 14px;box-shadow:0 24px 60px rgba(11,20,40,.10);margin-top:44px;color:#0B1428}}
.dark .card{{background:rgba(255,255,255,.96);box-shadow:0 30px 70px rgba(0,0,0,.35)}}
.ch{{display:flex;justify-content:space-between;align-items:center;padding-bottom:22px;border-bottom:2px solid #E3E9F4}}
.ch b{{font-family:'AB';font-weight:400;font-size:36px}}
.badge{{background:#E8F0FF;color:#1743C4;border-radius:30px;padding:9px 20px;font-weight:700;font-size:24px}}
.row{{display:flex;justify-content:space-between;align-items:center;padding:24px 0;border-bottom:2px solid #EEF2F8}}
.row:last-child{{border-bottom:0}}
.row .n{{font-weight:700;font-size:31px}} .row .d{{font-size:25px;color:#5F6B84;margin-top:6px}}
.val{{font-weight:800;font-size:28px;border-radius:30px;padding:9px 20px;white-space:nowrap}}
.val.neutral{{color:#0B1428}} .val.warn{{background:#FFF3D6;color:#8A5A00}}
.val.bad{{background:#FDE7E7;color:#B42318}} .val.good{{background:#E3F4E8;color:#1D7A3E}}
.tot{{display:flex;justify-content:space-between;padding:22px 0 20px;border-top:2px solid #0B1428;font-family:'AB';font-size:32px}}
.bar{{padding:20px 0}} .bar .bl{{display:flex;justify-content:space-between;font-weight:700;font-size:29px;margin-bottom:12px}}
.bar .bt{{height:18px;border-radius:10px;background:#E8EDF6;overflow:hidden}} .bar .bf{{height:100%;border-radius:10px;background:linear-gradient(90deg,#1F56F0,#22D3FF)}}
.body{{font-size:36px;line-height:1.36;margin-top:40px;color:#53607A}}
.body .hl{{color:#0B1428;font-weight:800}} .dark .body{{color:#C9D4EA}} .dark .body .hl{{color:#fff}}
/* price */
.pr{{display:flex;align-items:flex-end;gap:22px;margin-top:40px}}
.old{{white-space:nowrap;font-size:44px;font-weight:700;color:#8C97AE;text-decoration:line-through;text-decoration-thickness:4px;margin-bottom:22px}}
.new{{white-space:nowrap;font-family:'AB';font-size:124px;line-height:.9;color:#1F56F0;letter-spacing:-.03em}} .dark .new{{color:#fff}}
.per{{white-space:nowrap;font-size:42px;font-weight:700;margin-bottom:20px;color:#53607A}} .dark .per{{color:#C9D4EA}}
.lines{{margin-top:38px;display:grid;grid-template-columns:1fr;gap:18px}}
.lines div{{display:flex;gap:14px;align-items:center;font-size:31px;font-weight:600}}
.ok{{flex:none;width:40px;height:40px;border-radius:50%;background:#1F56F0;display:grid;place-items:center}}
.dark .ok{{background:#22D3FF}}
.ok svg{{width:24px;height:24px;color:#fff}} .dark .ok svg{{color:#0B1F55}}
/* count */
.big{{font-family:'AB';font-size:520px;line-height:.78;letter-spacing:-.04em;background:linear-gradient(180deg,#fff 30%,#8DB2FF);-webkit-background-clip:text;color:transparent}}
.biglbl{{font-family:'AB';font-size:96px;margin-left:24px;color:#22D3FF}}
/* compare */
.cmp{{display:flex;flex-direction:column;gap:30px;margin-top:20px}}
.cbox{{border-radius:28px;padding:36px 40px;display:flex;gap:28px;align-items:flex-start}}
.cbox.b{{background:#fff;border:2px dashed #D3DBE8}} .cbox.g{{background:#0B2466;color:#fff;box-shadow:0 24px 60px rgba(11,36,102,.3)}}
.cbox .ic{{flex:none;width:64px;height:64px;border-radius:50%;display:grid;place-items:center;font-family:'AB';font-size:34px}}
.cbox.b .ic{{background:#FDE7E7;color:#B42318}} .cbox.g .ic{{background:#22D3FF;color:#0B1F55}}
.cbox small{{display:block;font-weight:800;font-size:25px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:10px;opacity:.65}}
.cbox p{{font-size:35px;line-height:1.35;font-weight:600}}
.topic{{font-family:'AB';font-size:88px;letter-spacing:-.02em}}
/* quiz */
.opts{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:50px}}
.opt{{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:30px;display:flex;gap:22px;align-items:center;font-weight:700;font-size:33px;line-height:1.2}}
.opt b{{flex:none;width:70px;height:70px;border-radius:18px;background:#fff;color:#1743C4;display:grid;place-items:center;font-family:'AB';font-size:38px}}
/* soon */
.soonname{{display:inline-flex;align-items:center;gap:16px;background:rgba(34,211,255,.12);border:2px solid rgba(34,211,255,.45);color:#22D3FF;border-radius:40px;padding:12px 28px 12px 18px;font-weight:800;font-size:32px;align-self:flex-start;margin-bottom:38px}}
.soonname i{{width:14px;height:14px;border-radius:50%;background:#22D3FF;box-shadow:0 0 0 8px rgba(34,211,255,.18)}}
/* festive */
.fest{{position:absolute;inset:0}}
.fest h1{{font-size:150px}}
.sign{{margin-top:40px;font-weight:800;font-size:30px;color:#22D3FF;letter-spacing:.02em}}
"""

OK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def top(s, pg):
    right = f'<div class="pg">{pg}</div>' if pg else ('<div class="pill-o">Lançamento · 18/12</div>' if s.get("badge18") else "")
    return f'<div class="top">{LOGO[s["theme"]]}{right}</div>'

def bot(s, left="@repcontroloficial"):
    cta = f'<div class="cta">{html.escape(s["cta"])}</div>' if s.get("cta") else ""
    return f'<div class="bot"><div class="handle">{left}</div>{cta}</div>'

def tsize(t):
    n = len(re.sub(r"[\[\]]", "", t))
    return "" if n <= 34 else ("m" if n <= 52 else "s")

def tree_svg():
    # Árvore de Natal feita de fios: linhas diagonais com pontos de luz e uma estrela
    import random
    random.seed(7)
    parts = []
    cx, top_y, h = 540, 240, 470
    for i in range(14):
        y = top_y + 40 + i * (h / 14)
        w = 28 + i * 24
        parts.append(f'<path d="M{cx-w} {y+18} Q{cx} {y-10} {cx+w} {y+18}" fill="none" stroke="#8DB2FF" stroke-opacity="{0.35+0.03*i:.2f}" stroke-width="3"/>')
        for j in range(2 + i // 3):
            x = cx - w + (2 * w) * random.random()
            col = random.choice(["#22D3FF", "#FFFFFF", "#FFD36E"])
            parts.append(f'<circle cx="{x:.0f}" cy="{y+12:.0f}" r="{random.choice([5,6,7])}" fill="{col}"/>')
    parts.append(f'<path d="M{cx} {top_y-62} l15 34 37 4 -28 25 8 36 -32 -19 -32 19 8 -36 -28 -25 37 -4z" fill="#FFD36E"/>')
    parts.append(f'<rect x="{cx-26}" y="{top_y+h+30}" width="52" height="46" rx="8" fill="#1F56F0"/>')
    return f'<svg class="fest" viewBox="0 0 1080 1350" style="top:-20px">{"".join(parts)}</svg>'

def fireworks_svg():
    import math
    parts = []
    for cx, cy, r, col, n in [(250, 330, 150, "#22D3FF", 22), (820, 270, 190, "#8DB2FF", 26), (600, 520, 110, "#FFD36E", 18), (930, 620, 80, "#22D3FF", 14)]:
        for k in range(n):
            a = 2 * math.pi * k / n
            x1, y1 = cx + math.cos(a) * r * .28, cy + math.sin(a) * r * .28
            x2, y2 = cx + math.cos(a) * r, cy + math.sin(a) * r
            parts.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-opacity=".85"/>')
            parts.append(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="5" fill="{col}"/>')
    return f'<svg class="fest" viewBox="0 0 1080 1350">{"".join(parts)}</svg>'

def slide_html(s, pg=None):
    k, th = s["k"], s["theme"]
    note = f'<div class="note">{s["note"]}</div>' if s.get("note") else ""
    eb = f'<div class="eyebrow">{html.escape(s["eyebrow"])}</div>' if s.get("eyebrow") else ""
    if k in ("hero", "cta", "launch"):
        mid = f'{eb}<h1 class="{tsize(s["title"])}">{hl(s["title"])}</h1>' + (f'<div class="sub">{html.escape(s["sub"])}</div>' if s.get("sub") else "")
        inner = top(s, pg) + f'<div class="mid">{mid}</div>' + bot(s)
    elif k == "step":
        tip = f'<div class="tip">{OK}{html.escape(s["tip"])}</div>' if s.get("tip") else ""
        inner = top(s, pg) + f'<div class="mid step"><div class="num">{s["num"]}</div><h2>{html.escape(s["title"])}</h2><p>{html.escape(s["text"])}</p>{tip}</div>' + bot(s)
    elif k == "card":
        c = s["card"]
        rows = ""
        for n, d, v, tone in c.get("rows", []):
            rows += f'<div class="row"><div><div class="n">{html.escape(n)}</div><div class="d">{html.escape(d)}</div></div><div class="val {tone}">{html.escape(v)}</div></div>'
        for n, pct in c.get("bars", []):
            rows += f'<div class="bar"><div class="bl"><span>{html.escape(n)}</span><span>{pct}%</span></div><div class="bt"><div class="bf" style="width:{pct}%"></div></div></div>'
        if c.get("total"):
            rows += f'<div class="tot"><span>{c["total"][0]}</span><span>{c["total"][1]}</span></div>'
        card = f'<div class="card"><div class="ch"><b>{html.escape(c["title"])}</b><span class="badge">{html.escape(c["badge"])}</span></div>{rows}</div>'
        inner = top(s, pg) + f'<div class="mid">{eb}<h1 class="s">{hl(s["title"])}</h1>{card}<div class="body">{hl(s["body"])}</div></div>' + bot(s, "repcontroltex.com.br")
    elif k == "price":
        lines = "".join(f'<div><span class="ok">{OK}</span>{html.escape(l)}</div>' for l in s["lines"])
        inner = top(s, pg) + f'<div class="mid">{eb}<h1 class="s">{hl(s["title"])}</h1><div class="pr"><div class="old">{s["old"]}</div><div class="new">{s["new"]}</div><div class="per">{s["per"]}</div></div><div class="lines">{lines}</div><div class="body">{html.escape(s["body"])}</div></div>' + bot(s, "Plano Essencial")
    elif k == "count":
        inner = top(s, pg) + f'<div class="mid"><div class="eyebrow">Lançamento · 18 de dezembro</div><div style="display:flex;align-items:flex-end"><div class="big">{s["num"]}</div><div class="biglbl">{s["label"]}</div></div><h1 class="s" style="margin-top:40px">{hl(s["title"])}</h1></div>' + bot(s)
    elif k == "compare":
        inner = top(s, pg) + f'<div class="mid"><div class="eyebrow">Planilha x REP CONTROL TEX</div><div class="topic">{html.escape(s["topic"])}</div><div class="cmp" style="margin-top:44px"><div class="cbox b"><div class="ic">✕</div><div><small>Na planilha</small><p>{html.escape(s["bad"])}</p></div></div><div class="cbox g"><div class="ic">✓</div><div><small>No REP CONTROL TEX</small><p>{html.escape(s["good"])}</p></div></div></div></div>' + bot(s)
    elif k == "quiz":
        opts = "".join(f'<div class="opt"><b>{a}</b>{html.escape(t)}</div>' for a, t in s["options"])
        inner = top(s, pg) + f'<div class="mid">{eb}<h1 class="s">{hl(s["title"])}</h1><div class="opts">{opts}</div></div>' + bot(s)
    elif k == "soon":
        inner = top(s, pg) + f'<div class="mid">{eb}<div class="soonname"><i></i>{html.escape(s["name"])}</div><h1 class="s">{hl(s["title"])}</h1><div class="sub">{html.escape(s["sub"])}</div></div>' + bot(s)
    elif k in ("natal", "anonovo"):
        art = tree_svg() if k == "natal" else fireworks_svg()
        inner = top(s, pg) + f'<div class="mid" style="justify-content:flex-end;padding-bottom:20px"><h1>{hl(s["title"])}</h1><div class="sub" style="font-size:34px">{html.escape(s["sub"])}</div><div class="sign">{html.escape(s["sign"])}</div></div>' + bot(s)
        return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{th}"><div class="tex"></div>{art}<div class="wrap">{inner}</div></body></html>'
    else:
        raise ValueError(k)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{th}"><div class="tex"></div><div class="glow"></div>{note}<div class="wrap">{inner}</div></body></html>'

def files_for(p):
    n = len(p["slides"])
    if n == 1:
        return [f'{p["id"]}.jpg']
    return [f'{p["id"]}-{i+1}.jpg' for i in range(n)]

async def main(only=None):
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for p in POSTS:
            if only and p["id"] not in only: continue
            n = len(p["slides"])
            for i, (s, fn) in enumerate(zip(p["slides"], files_for(p))):
                h = slide_html(s, f"{i+1}/{n}" if n > 1 else None)
                hp = os.path.join(OUT, fn.replace(".jpg", ".html"))
                open(hp, "w").write(h)
                await pg.goto("file://" + hp)
                await pg.evaluate("document.fonts.ready")
                await pg.screenshot(path=os.path.join(OUT, fn), type="jpeg", quality=92)
                # sanity: content overflow
                ov = await pg.evaluate("(()=>{const m=document.querySelector('.mid');const w=document.querySelector('.wrap');return m? (m.scrollHeight>m.clientHeight+2 || w.scrollHeight>1350):false})()")
                if ov: print("OVERFLOW", fn)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or None))
