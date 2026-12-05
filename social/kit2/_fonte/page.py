import sys, os, html, json, datetime, calendar
sys.path.insert(0, os.path.dirname(__file__))
from posts import POSTS
from build import files_for

D = os.path.dirname(os.path.abspath(__file__))
WD = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
MES = {12: "dezembro", 1: "janeiro"}
FASECOR = {"Contagem": "c1", "Lançamento": "c2", "Natal": "c3", "Fim de ano": "c1", "Ano Novo": "c3", "Janeiro": "c4"}

def imgs(p):
    if p.get("pronto"):
        return [f"img/{p['id']}.jpg"]
    return [f"img/{f}" for f in files_for(p)]

def e(t): return html.escape(t)

bydate = {p["data"]: p for p in POSTS}

def month(y, m):
    cal = calendar.Calendar(0).monthdayscalendar(y, m)
    cells = "".join(f'<div class="wd">{w}</div>' for w in WD)
    for wk in cal:
        for d in wk:
            if d == 0:
                cells += '<div class="day out"></div>'; continue
            ds = f"{y}-{m:02d}-{d:02d}"
            p = bydate.get(ds)
            extra = ""
            if ds == "2026-12-05": extra = '<span class="done">Carrossel kit 1 publicado</span>'
            if ds == "2026-12-06": extra = '<span class="done">Reels kit 1 (agendado)</span>'
            if p:
                cls = FASECOR[p["fase"]]
                cells += f'<a class="day has {cls}" href="#{p["id"]}"><b>{d}</b><span>{e(p["tema"].split(" (")[0])}</span></a>'
            else:
                cells += f'<div class="day{" past" if (y==2026 and m==12 and d<5) else ""}"><b>{d}</b>{extra}</div>'
    return f'<div class="month"><h3>{MES[m].capitalize()} {y}</h3><div class="grid">{cells}</div></div>'

rows = ""
fase_prev = None
for p in POSTS:
    if p["fase"] != fase_prev:
        rows += f'<h2 class="fase">{e(p["fase"])}</h2>'
        fase_prev = p["fase"]
    dt = datetime.date.fromisoformat(p["data"])
    im = imgs(p)
    shots = "".join(f'<img src="{s}" alt="{e(p["tema"])}, imagem {i+1}" loading="lazy">' for i, s in enumerate(im))
    nav = f'<div class="nav"><button aria-label="Anterior" data-d="-1">‹</button><span>{len(im)} imagens</span><button aria-label="Próxima" data-d="1">›</button></div>' if len(im) > 1 else ""
    if p["formato"] == "Reels": nav = '<div class="nav"><span>Quadro do vídeo de 15 s</span></div>'
    status = '<span class="tag ok">Pronto (kit 1)</span>' if p.get("pronto") else '<span class="tag new">Novo</span>'
    dep = f'<p class="dep">Depende de: {e(p["depende"])}</p>' if p.get("depende") else ""
    fb = "Reels" if p["formato"] == "Reels" else ("várias fotos" if len(im) > 1 else "foto")
    rows += f'''<article class="post" id="{p["id"]}">
  <div class="media"><div class="strip">{shots}</div>{nav}</div>
  <div class="info">
    <div class="when"><span class="d">{dt.day:02d}/{dt.month:02d}</span><span class="w">{WD[dt.weekday()]} · {p["hora"]}</span>{status}</div>
    <h4>{e(p["tema"])}</h4>
    <p class="fmt">{e(p["formato"])} no Instagram · {fb} no Facebook</p>
    {dep}
    <pre class="cap">{e(p["legenda"])}</pre>
  </div>
</article>'''

n_new = sum(1 for p in POSTS if not p.get("pronto"))
n_img = sum(len(p["slides"]) for p in POSTS)

page = f'''<title>Calendário Dez–Jan</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800;900&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
/* VOICE work: calendário editorial para aprovar
   IDEA a agenda de publicação de uma agência, na identidade REP CONTROL TEX
   PICTURE os dois meses em grade, cada dia com post marcado e clicável
   COLOUR azul-marinho #0B2466 em faixa, azul #1F56F0, ciano #22D3FF, dourado festivo #E8A93B
   TYPE Archivo 900 + Manrope
   LAYOUT faixa azul com título e números; dois meses lado a lado; lista de posts com prévia à esquerda e legenda à direita; no celular tudo empilhado */
:root{{color-scheme:light dark;--bg:light-dark(#F4F7FD,#0A1226);--card:light-dark(#FFFFFF,#111C36);--ink:light-dark(#0B1428,#EEF3FB);--mute:light-dark(#53607A,#9FB0CC);--line:light-dark(#DFE5F0,#22304F);--blue:light-dark(#1F56F0,#5B8CFF);--c1:light-dark(#E3ECFF,#1A2B57);--c2:light-dark(#1F56F0,#2F64F5);--c3:light-dark(#FCEBC8,#4A3A17);--c4:light-dark(#DDF5FB,#103845)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.55 Manrope,system-ui,sans-serif;margin:0;overflow-x:clip}}
.pad{{padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.hero{{background:#0B2466;color:#fff;margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 40px);padding-bottom:40px}}
.in{{max-width:1240px;margin:0 auto}}
.hero h1{{font:900 clamp(32px,5vw,52px)/1.05 Archivo,sans-serif;letter-spacing:-.02em;margin:0 0 12px}}
.hero p{{margin:0;max-width:760px;color:#C9D4EA;font-size:17px}}
.nums{{display:grid;grid-template-columns:repeat(auto-fit,minmax(9em,1fr));gap:12px;margin-top:28px}}
.nums div{{background:rgba(255,255,255,.08);border-radius:14px;padding:14px 16px}}
.nums b{{display:block;font:900 32px/1 Archivo,sans-serif;white-space:nowrap}}
.nums span{{font-size:14px;color:#C9D4EA}}
.cal{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:24px;padding-block:32px}}
.month h3{{font:900 24px/1.1 Archivo,sans-serif;margin:0 0 12px}}
.grid{{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}}
.wd{{font-size:13px;color:var(--mute);font-weight:700;padding:2px 4px}}
.day{{min-height:74px;border-radius:10px;background:var(--card);border:1px solid var(--line);padding:6px;font-size:13px;line-height:1.2;color:var(--ink);text-decoration:none;display:flex;flex-direction:column;gap:4px}}
.day.out{{background:none;border:0}}
.day.past{{opacity:.4}}
.day b{{font-weight:800;font-size:14px}}
.day span{{font-weight:600;overflow-wrap:anywhere;hyphens:auto;overflow:hidden;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical}}
.day.has{{border-color:transparent}}
.day.c1{{background:var(--c1)}} .day.c2{{background:var(--c2);color:#fff}} .day.c3{{background:var(--c3)}} .day.c4{{background:var(--c4)}}
.day.has:hover{{outline:2px solid var(--blue)}}
.done{{font-size:12px;color:var(--blue);font-weight:700}}
.legend{{display:flex;flex-wrap:wrap;gap:14px;font-size:14px;color:var(--mute);margin-top:12px}}
.legend i{{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:6px}}
.notes{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 24px;margin-bottom:8px}}
.notes h2{{font:900 22px/1.2 Archivo,sans-serif;margin:0 0 8px}}
.notes ul{{margin:0;padding-left:20px}} .notes li{{margin:6px 0}}
.fase{{font:900 28px/1.1 Archivo,sans-serif;margin:44px 0 16px;letter-spacing:-.01em}}
.post{{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:28px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;margin-bottom:16px;scroll-margin-top:16px}}
.strip{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;border-radius:10px;scrollbar-width:thin}}
.strip img{{flex:0 0 100%;width:100%;aspect-ratio:4/5;object-fit:cover;scroll-snap-align:start;display:block}}
.nav{{display:flex;justify-content:space-between;align-items:center;margin-top:8px;font-size:14px;color:var(--mute)}}
.nav button{{width:44px;height:36px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:22px;cursor:pointer}}
.nav button:hover{{border-color:var(--blue)}}
.when{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}}
.when .d{{font:900 36px/1 Archivo,sans-serif;color:var(--blue)}}
.when .w{{font-weight:700;color:var(--mute)}}
.tag{{font-size:13px;font-weight:800;border-radius:20px;padding:3px 10px}}
.tag.new{{background:var(--c1);color:var(--blue)}} .tag.ok{{background:light-dark(#E3F4E8,#15382A);color:light-dark(#1D7A3E,#7FD79F)}}
.post h4{{font:900 22px/1.2 Archivo,sans-serif;margin:10px 0 4px}}
.fmt{{margin:0 0 12px;color:var(--mute);font-size:15px}}
.dep{{margin:0 0 12px;font-size:15px;font-weight:700;color:light-dark(#8A5A00,#F2C46B)}}
.cap{{white-space:pre-wrap;overflow-wrap:anywhere;font:15px/1.55 Manrope,system-ui,sans-serif;margin:0;background:var(--bg);border-radius:12px;padding:16px;max-height:420px;overflow:auto}}
footer{{padding-block:32px 48px;color:var(--mute);font-size:14px}}
@media(max-width:700px){{.post{{grid-template-columns:minmax(0,1fr)}}.day{{min-height:56px;padding:4px}}.day span{{display:none}}.day.has b::after{{content:"•";margin-left:3px}}}}
</style>
<header class="hero pad"><div class="in">
<h1>Calendário de conteúdo: dezembro e janeiro</h1>
<p>REP CONTROL TEX no Instagram e no Facebook, de 9/12 a 29/1: contagem para o lançamento de 18/12, Natal, Ano Novo e um janeiro de funcionalidades. Aprovado em 05/12: cada post está agendado para sair sozinho no dia e hora marcados, com aviso no seu celular.</p>
<div class="nums"><div><b>{len(POSTS)}</b><span>posts</span></div><div><b>{n_new}</b><span>novos, {n_img} artes</span></div><div><b>3x</b><span>por semana (seg, qua, sex)</span></div><div><b>18/12</b><span>lançamento</span></div></div>
</div></header>
<main class="pad"><div class="in">
<section class="cal">{month(2026,12)}{month(2027,1)}</section>
<div class="legend"><span><i style="background:var(--c1)"></i>Contagem e fim de ano</span><span><i style="background:var(--c2)"></i>Lançamento</span><span><i style="background:var(--c3)"></i>Natal e Ano Novo</span><span><i style="background:var(--c4)"></i>Janeiro: funcionalidades</span></div>
<div class="notes" style="margin-top:28px"><h2>Como vai ao ar</h2><ul>
<li>Horário padrão 12h (Brasília). Lançamento às 9h do dia 18, Natal e Ano Novo às 10h, véspera do lançamento às 18h.</li>
<li>Os posts de 18/12 em diante dizem que o app está no ar: confirme que ele abre nesse dia e que o link da bio leva ao cadastro.</li>
<li>Nomes de clientes e fábricas e os valores nas telas são ilustrativos, e cada arte avisa isso.</li>
<li>No Facebook os carrosséis saem como post de várias fotos, na mesma ordem.</li>\n<li>As peças do kit 1 já saíram: card de comissão em 27/11, carrossel em 05/12 e Reels na noite de 05/12.</li>
</ul></div>
{rows}
</div></main>
<footer class="pad"><div class="in">Artes em 1080 x 1350 (4:5). Prévias reduzidas nesta página.</div></footer>
<script>{{
document.querySelectorAll('.post').forEach(function(a){{
  var s=a.querySelector('.strip');
  a.querySelectorAll('.nav button').forEach(function(b){{
    b.addEventListener('click',function(){{s.scrollBy({{left:Number(b.dataset.d)*s.clientWidth,behavior:'smooth'}});}});
  }});
  s.tabIndex=0;
  s.addEventListener('keydown',function(ev){{if(ev.key==='ArrowRight')s.scrollBy({{left:s.clientWidth,behavior:'smooth'}});if(ev.key==='ArrowLeft')s.scrollBy({{left:-s.clientWidth,behavior:'smooth'}});}});
}});
}}</script>
'''
open(os.path.join(D, "pub", "calendario-dez-jan.html"), "w").write(page)
print("ok", len(page))
