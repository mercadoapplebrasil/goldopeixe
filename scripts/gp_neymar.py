#!/usr/bin/env python3
"""Gera /neymar/index.html (Central de dados do Neymar no Peixe) a partir de dados/neymar.json.

Uso:  python3 scripts/gp_neymar.py
A casca (cabeçalho, rodapé, tema, fontes) vem de privacidade/index.html, para ficar igual ao resto do site.
Os lances de 2026 são lidos na hora de dados/central.json (planilha Fichas Técnicas), sem passar por aqui.
"""
import json, re, html, pathlib, datetime

R = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((R / "dados" / "neymar.json").read_text(encoding="utf-8"))
URL = "https://goldopeixe.com.br/neymar/"
TIT = "Neymar no Santos: gols, jogos e recordes | Gol do Peixe"
e = html.escape


def br(n):
    return f"{n:,}".replace(",", ".")


def dec(x):
    return f"{x:.2f}".replace(".", ",")


def fonte(f, pre="Fonte: "):
    if not f or not f.get("u"):
        return ""
    return f'{pre}<a href="{e(f["u"])}" rel="noopener">{e(f["v"])}</a>'


def fontes(lst):
    return "Fontes: " + ", ".join(f'<a href="{e(f["u"])}" rel="noopener">{e(f["v"])}</a>' for f in lst) + "."


T = D["total"]
P1, P2 = D["passagens"]
assert P1["gols"] + P2["gols"] == T["gols"], "gols: passagens não fecham com o total"
assert P1["jogos"] + P2["jogos"] == T["jogos"], "jogos: passagens não fecham com o total"
seg = [t for t in D["temporadas"] if t["ano"] >= 2025]
assert sum(t["gols"] for t in seg) == P2["gols"], "gols por ano da 2ª passagem não fecham"
assert sum(t["jogos"] for t in seg) == P2["jogos"], "jogos por ano da 2ª passagem não fecham"

art = D["artilheiros"]
ele = next(a for a in art if a.get("ele"))
assert ele["gols"] == T["gols"], "lista de artilheiros desatualizada"
art = sorted(art, key=lambda a: -a["gols"])
pos = [a["nome"] for a in art].index(ele["nome"]) + 1
assert pos == T["posicao"], "posição na artilharia não bate com a lista"
acima = [a for a in art if a["gols"] > ele["gols"]]
alvo = min(a["gols"] for a in acima)
alvos = [a["nome"] for a in acima if a["gols"] == alvo]
falta_emp = alvo - ele["gols"]
falta_pas = falta_emp + 1
nova_pos = pos - len(alvos)
nomes_alvo = " e ".join(alvos)
media = T["gols"] / T["jogos"]
L = D["libertadores"]
falta_jogos = D["meta_jogos"] - T["jogos"]
ate = datetime.date.fromisoformat(D["contrato"]["ate"])
ate_txt = ate.strftime("%d/%m/%Y")

DESC = (f"Central de dados do Neymar no Santos: {T['gols']} gols em {T['jogos']} jogos, as duas passagens, "
        f"a artilharia histórica, títulos e o que falta para as próximas marcas.")

CAMISA = '''<svg class="camisa" viewBox="0 0 64 64" role="img" aria-label="Camisa listrada número 10, Neymar"><defs><clipPath id="cj"><path d="M20 6 L8 12 L3 26 L13 30 L15 24 V58 H49 V24 L51 30 L61 26 L56 12 L44 6 Q32 15 20 6Z"/></clipPath></defs><g clip-path="url(#cj)"><rect width="64" height="64" fill="#f5f6f4"/><rect x="15" width="6" height="64" fill="#0b0c0b"/><rect x="29" width="6" height="64" fill="#0b0c0b"/><rect x="43" width="6" height="64" fill="#0b0c0b"/><rect x="0" width="7" height="64" fill="#0b0c0b"/><rect x="57" width="7" height="64" fill="#0b0c0b"/></g><path d="M20 6 L8 12 L3 26 L13 30 L15 24 V58 H49 V24 L51 30 L61 26 L56 12 L44 6 Q32 15 20 6Z" fill="none" stroke="#f5c400" stroke-width="2.2" stroke-linejoin="round"/><path d="M20 6 Q32 15 44 6" fill="none" stroke="#f5c400" stroke-width="3.4"/><rect x="15" y="17" width="34" height="29" rx="3" fill="#0b0c0b"/><text x="32" y="25" text-anchor="middle" font-family="Archivo,Arial,sans-serif" font-weight="700" font-size="6.6" letter-spacing=".4" fill="#f5f6f4">NEYMAR</text><text x="32" y="42" text-anchor="middle" font-family="Bowlby One,Arial Black,sans-serif" font-size="15" fill="#f5c400">10</text></svg>'''

CSS = '''
.ny-capa{background:#111312;color:#f5f6f4;border:1px solid #2a2f2d;border-radius:16px;padding:20px 18px;margin-top:16px;position:relative;overflow:hidden}
.ny-capa .tg{display:block;width:fit-content;background:#f5c400;color:#111312;font-weight:700;font-size:12px;line-height:1;letter-spacing:.08em;text-transform:uppercase;padding:6px 9px;border-radius:6px}
.marca{display:inline-block;padding:9px 0}
.ny-capa h1{margin:14px 0 10px;font-size:clamp(44px,13vw,72px);line-height:.92;color:#f5f6f4;padding-right:96px}
.ny-capa h1 b{color:#f5c400;font-weight:inherit}
.ny-capa .lead{color:#d5dad7;max-width:30em;margin:0;position:relative;z-index:1}
.ny-capa .camisa{position:absolute;right:10px;top:14px;width:92px;height:92px}
@media(max-width:400px){.ny-capa .camisa{width:70px;height:70px}}
.ny-tres{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:18px 0 0;padding:0;list-style:none;position:relative;z-index:1}
.ny-tres li{background:#1c201e;border:1px solid #2f3532;border-radius:12px;padding:12px 6px;text-align:center;margin:0;max-width:none}
.ny-tres strong{display:block;font-family:var(--fd);font-weight:800;font-size:clamp(36px,11vw,56px);line-height:1;color:#f5c400}
.ny-tres span{display:block;font-size:13px;line-height:1.25;color:#d5dad7;margin-top:4px}
.ny-ind{display:flex;gap:8px;overflow-x:auto;padding:14px 0 4px;margin:0;list-style:none;scrollbar-width:none}
.ny-ind::-webkit-scrollbar{display:none}
.ny-ind li{margin:0;flex:none}
.ny-ind a{display:flex;align-items:center;min-height:44px;padding:0 16px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font-weight:600;font-size:15px;text-decoration:none;white-space:nowrap}
.ny h2{font-family:var(--fd);text-transform:uppercase;font-weight:800;font-size:28px;line-height:1.05;letter-spacing:.01em;margin:0 0 12px}
.ny .card{scroll-margin-top:12px}
.ny .sub{color:var(--mute);font-size:15px;margin:-6px 0 12px}
.ny .ff{color:var(--mute);font-size:13.5px;line-height:1.5;margin:12px 0 0;max-width:none}
.ny .ff a{color:var(--mute)}
.ny-pas{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:520px){.ny-pas{grid-template-columns:1fr}}
.ny-pas>div{border:1px solid var(--line);border-radius:12px;padding:14px}
.ny-pas small{display:block;font-weight:700;font-size:12px;letter-spacing:.07em;text-transform:uppercase;color:var(--mute)}
.ny-pas strong{display:block;font-family:var(--fd);font-weight:800;font-size:52px;line-height:1;margin:6px 0 2px}
.ny-pas b{font-weight:600}
.ny-pas p{font-size:14.5px;color:var(--mute);margin:8px 0 0;line-height:1.45}
.ny-bar{list-style:none;padding:0;margin:0}
.ny-bar li{display:grid;grid-template-columns:54px 1fr 40px;align-items:center;gap:10px;margin:0 0 8px;max-width:none}
.ny-bar.nomes li{grid-template-columns:minmax(96px,36%) 1fr 52px}
.ny-bar .r{font-weight:600;font-size:15px;line-height:1.2}
.ny-bar .r small{display:block;font-weight:400;font-size:12.5px;color:var(--mute)}
.ny-bar .t{height:16px;background:color-mix(in srgb,var(--ink) 9%,transparent);border-radius:4px;overflow:hidden}
.ny-bar .t i{display:block;height:100%;background:var(--ink);opacity:.55;border-radius:0 4px 4px 0;min-width:3px}
.ny-bar .v{font-family:var(--fd);font-weight:800;font-size:22px;text-align:right;line-height:1}
.ny-bar li.ele .t i{background:#c99700;opacity:1}
html[data-theme="dark"] .ny-bar li.ele .t i{background:#f5c400}
.ny-bar li.ele .r,.ny-bar li.ele .v{color:var(--ac)}
.ny-bar .sep{display:block;grid-column:1/-1;border-top:1px dashed var(--line);margin:4px 0}
.ny-met{display:grid;gap:10px}
.ny-met>div{border:1px solid var(--line);border-radius:12px;padding:14px}
.ny-met h3{font-size:17px;margin:0 0 8px;line-height:1.25}
.ny-met .pb{height:14px;background:color-mix(in srgb,var(--ink) 9%,transparent);border-radius:99px;overflow:hidden}
.ny-met .pb i{display:block;height:100%;background:#c99700;border-radius:99px}
html[data-theme="dark"] .ny-met .pb i{background:#f5c400}
.ny-met .esc{display:flex;justify-content:space-between;gap:8px;font-size:13px;font-weight:600;color:var(--mute);margin:6px 0 8px}
.ny-met p{margin:0;font-size:16px;line-height:1.45}
.ny-met p b{font-family:var(--fd);font-weight:800;font-size:26px;color:var(--ac);vertical-align:-2px}
.ny-tit{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
@media(max-width:520px){.ny-tit{grid-template-columns:1fr}}
.ny-tit li{display:flex;gap:12px;align-items:baseline;border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0;max-width:none}
.ny-tit b{font-family:var(--fd);font-weight:800;font-size:24px;line-height:1;color:var(--ac);flex:none}
.ny-tit span{font-weight:600;line-height:1.3}
.ny-tit small{display:block;font-weight:400;font-size:13.5px;color:var(--mute)}
.ny h3.h3{font-size:17px;margin:16px 0 4px}
.ny-lt{list-style:none;padding:0 0 0 18px;margin:0;border-left:2px solid var(--line)}
.ny-lt li{position:relative;margin:0 0 14px;max-width:none}
.ny-lt li::before{content:"";position:absolute;left:-25px;top:7px;width:12px;height:12px;border-radius:50%;background:var(--ac);border:2px solid var(--card)}
.ny-lt b{display:block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);font-weight:700}
.ny-lt span{display:block;line-height:1.45}
.ny-lt a{font-size:13.5px;color:var(--mute)}
.ny-q{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0 0 12px;padding:0;list-style:none}
.ny-q li{border:1px solid var(--line);border-radius:12px;padding:10px 4px;text-align:center;margin:0;max-width:none}
.ny-q strong{display:block;font-family:var(--fd);font-weight:800;font-size:34px;line-height:1}
.ny-q span{display:block;font-size:11.5px;color:var(--mute);line-height:1.2;margin-top:3px}
.ny-lc{list-style:none;padding:0;margin:0}
.ny-lc li{display:grid;grid-template-columns:64px 1fr;gap:10px;padding:10px 0;border-top:1px solid var(--line);margin:0;max-width:none}
.ny-lc time{font-size:13px;font-weight:700;color:var(--mute);line-height:1.5}
.ny-lc b{font-weight:700}
.ny-lc small{display:block;color:var(--mute);font-size:13.5px;line-height:1.35}
.ny-ht{list-style:none;padding:0;margin:0}
.ny-ht li{display:grid;grid-template-columns:58px 1fr 40px;gap:10px;align-items:center;padding:10px 0;border-top:1px solid var(--line);margin:0;max-width:none}
.ny-ht time{font-size:13px;font-weight:700;color:var(--mute);line-height:1.3}
.ny-ht b{font-weight:700;line-height:1.3}
.ny-ht small{display:block;color:var(--mute);font-size:13.5px}
.ny-ht strong{font-family:var(--fd);font-weight:800;font-size:34px;line-height:1;text-align:right;color:var(--ac)}
.ny-dias{font-family:var(--fd);font-weight:800;font-size:44px;line-height:1;color:var(--ac)}
.ny-volta{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
'''

# ---------- blocos ----------
tres = (f'<ul class="ny-tres"><li><strong>{T["gols"]}</strong><span>gols</span></li>'
        f'<li><strong>{T["jogos"]}</strong><span>jogos</span></li>'
        f'<li><strong>{pos}º</strong><span>maior artilheiro da história</span></li></ul>')

capa = (f'<section class="ny-capa" aria-label="Resumo">{CAMISA}<span class="tg">Central de dados</span>'
        f'<h1>Neymar<br><b>no Peixe</b></h1>'
        f'<p class="lead">Os números do camisa 10 pelo Santos, das duas passagens, com fonte em cada bloco. '
        f'Contrato até {ate_txt}.</p>{tres}</section>')

indice = ('<ul class="ny-ind" aria-label="Nesta página">'
          '<li><a href="#passagens">Passagens</a></li><li><a href="#anos">Ano a ano</a></li>'
          '<li><a href="#artilharia">Artilharia</a></li><li><a href="#metas">Metas de 2027</a></li>'
          '<li><a href="#hattricks">Hat-tricks</a></li><li><a href="#titulos">Títulos</a></li><li><a href="#linha">Linha do tempo</a></li>'
          '<li><a href="#lances">Lances de 2026</a></li><li><a href="#contagens">Sobre os números</a></li></ul>')

pas = ""
for p in D["passagens"]:
    m = p["gols"] / p["jogos"]
    pas += (f'<div><small>{e(p["nome"])} · {e(p["anos"])}</small><strong>{p["gols"]}</strong>'
            f'<b>gols em {p["jogos"]} jogos</b> · média de {dec(m)}'
            f'<p>{e(p["extra"])}</p></div>')
sec_pas = (f'<section class="card" id="passagens"><h2>As duas passagens</h2><div class="ny-pas">{pas}</div>'
           f'<p class="ff">Total: {T["gols"]} gols em {T["jogos"]} jogos, média de {dec(media)} por jogo. '
           f'{fonte(P1["fonte"], "Fontes: ")} (1ª passagem) e {fonte(T["fonte"], "")} (total). '
           f'A 2ª passagem é o total menos a 1ª.</p></section>')

mx = max(t["gols"] for t in D["temporadas"])
anos = ""
ant = None
for t in D["temporadas"]:
    if ant and t["ano"] - ant > 1:
        anos += '<li class="sep" aria-hidden="true"></li>'
    ant = t["ano"]
    jg = f'<small>{t["jogos"]} jogos</small>' if t.get("jogos") else ""
    anos += (f'<li><span class="r">{t["ano"]}{jg}</span><span class="t"><i style="width:{t["gols"]/mx*100:.1f}%"></i></span>'
             f'<span class="v">{t["gols"]}</span></li>')
sec_anos = (f'<section class="card" id="anos"><h2>Gols ano a ano</h2><p class="sub">Entre 2013 e 2025 ele jogou na Europa e na Arábia Saudita.</p>'
            f'<ul class="ny-bar">{anos}</ul><p class="ff">{e(D["temporadas_nota"])} {fontes(D["temporadas_fontes"])}</p></section>')

mxa = art[0]["gols"]
lst = ""
for i, a in enumerate(art, 1):
    cl = ' class="ele"' if a.get("ele") else ""
    lst += (f'<li{cl}><span class="r">{i}º {e(a["nome"])}</span><span class="t"><i style="width:{a["gols"]/mxa*100:.1f}%"></i></span>'
            f'<span class="v">{br(a["gols"])}</span></li>')
sec_art = (f'<section class="card" id="artilharia"><h2>Artilharia histórica do Santos</h2>'
           f'<p class="sub">Os dez maiores goleadores do clube. Neymar é o único da lista que jogou neste século.</p>'
           f'<ul class="ny-bar nomes">{lst}</ul><p class="ff">Contagem do Santos FC. {fontes(D["artilheiros_fontes"])}</p></section>')

plural = "os dois de uma vez" if len(alvos) > 1 else "ele"
m1 = (f'<div><h3>Subir para o {nova_pos}º lugar da artilharia</h3>'
      f'<div class="pb" role="img" aria-label="{ele["gols"]} de {alvo} gols"><i style="width:{ele["gols"]/alvo*100:.1f}%"></i></div>'
      f'<div class="esc"><span>Neymar · {ele["gols"]}</span><span>{e(nomes_alvo)} · {alvo}</span></div>'
      f'<p>Faltam <b>{falta_emp}</b> gols para empatar com {e(nomes_alvo)} e <b>{falta_pas}</b> para passar {plural}.</p></div>')
if falta_jogos > 0:
    m2 = (f'<div><h3>Chegar a {D["meta_jogos"]} jogos pelo Santos</h3>'
          f'<div class="pb" role="img" aria-label="{T["jogos"]} de {D["meta_jogos"]} jogos"><i style="width:{T["jogos"]/D["meta_jogos"]*100:.1f}%"></i></div>'
          f'<div class="esc"><span>Hoje · {T["jogos"]}</span><span>Meta · {D["meta_jogos"]}</span></div>'
          f'<p>Faltam <b>{falta_jogos}</b> jogos, pela contagem do clube.</p></div>')
else:
    m2 = f'<div><h3>{D["meta_jogos"]} jogos pelo Santos</h3><p>Marca alcançada: são {T["jogos"]} jogos.</p></div>'
fl = L["pele_gols"] - L["gols"]
m3 = (f'<div><h3>Passar Pelé como artilheiro do Santos na Libertadores</h3>'
      f'<div class="pb" role="img" aria-label="{L["gols"]} de {L["pele_gols"]} gols"><i style="width:{L["gols"]/L["pele_gols"]*100:.1f}%"></i></div>'
      f'<div class="esc"><span>Neymar · {L["gols"]} em {L["jogos"]} jogos</span><span>Pelé · {L["pele_gols"]} em {L["pele_jogos"]}</span></div>'
      f'<p>Faltam <b>{fl}</b> gols para igualar e <b>{fl+1}</b> para passar. {fonte(L["fonte"])}.</p></div>')
m4 = (f'<div><h3>Contrato</h3><p><span class="ny-dias" id="ny-dias"></span> <span id="ny-dias-t">Vai até {ate_txt}.</span></p>'
      f'<p style="font-size:14.5px;color:var(--mute);margin-top:6px">Renovação anunciada em {e(D["contrato"]["anuncio"])}. {fonte(D["contrato"]["fonte"])}.</p></div>')
sec_met = f'<section class="card" id="metas"><h2>Metas de 2027</h2><div class="ny-met">{m1}{m2}{m3}{m4}</div></section>'

tit = "".join(f'<li><b>{e(t["ano"])}</b><span>{e(t["nome"])}' + (f'<small>{e(t["nota"])}</small>' if t.get("nota") else "") + '</span></li>'
              for t in D["titulos"])
prem = "".join(f"<li>{e(p)}</li>" for p in D["premios"])
sec_tit = (f'<section class="card" id="titulos"><h2>{len(D["titulos"])} títulos pelo Santos</h2><ul class="ny-tit">{tit}</ul>'
           f'<h3 class="h3">Prêmios e marcas</h3><ul>{prem}</ul><p class="ff">{fonte(D["titulos_fonte"])}.</p></section>')

H = D.get("hattricks", [])
hl = "".join(f'<li><time>{e(h["data"][:5])}<br>{e(h["data"][6:])}</time><span><b>{e(h["jogo"])}</b>'
             f'<small>{e(h["comp"])}</small></span><strong>{h["gols"]}</strong></li>' for h in reversed(H))
n3 = sum(1 for h in H if h["gols"] == 3); n4 = sum(1 for h in H if h["gols"] == 4); n5 = sum(1 for h in H if h["gols"] >= 5)
sec_ht = (f'<section class="card" id="hattricks"><h2>{len(H)} hat-tricks pelo Santos</h2>'
          f'<p class="sub">Jogos com três gols ou mais: {n3} com três, {n4} com quatro e {n5} com cinco. '
          f'Somam {sum(h["gols"] for h in H)} gols. O número à direita é quantos ele fez no jogo.</p>'
          f'<ul class="ny-ht">{hl}</ul><p class="ff">{fontes(D["hattricks_fontes"])}</p></section>') if H else ""

lt = "".join(f'<li><b>{e(x["q"])}</b><span>{e(x["t"])}</span><a href="{e(x["f"]["u"])}" rel="noopener">{e(x["f"]["v"])}</a></li>'
             for x in D["linha"])
sec_lt = f'<section class="card" id="linha"><h2>Linha do tempo</h2><ol class="ny-lt">{lt}</ol></section>'

sec_lc = ('<section class="card" id="lances" hidden><h2>Lances de 2026</h2>'
          '<p class="sub" id="ny-lc-s"></p><ul class="ny-q" id="ny-lc-q"></ul><ul class="ny-lc" id="ny-lc-l"></ul>'
          '<p class="ff">Jogo a jogo da <a href="/dados/">Central de Dados</a> do site, que começou em agosto de 2026. '
          'Por isso estes números não são o total do ano.</p></section>')

cont = "".join(f"<li>{e(c)}</li>" for c in D["contagens"])
sec_ct = (f'<section class="card" id="contagens"><h2>Sobre os números</h2><ul>{cont}</ul>'
          f'<p class="ff">Dados conferidos em {e(D["atualizado"])}. Achou um erro? O site corrige.</p></section>')

volta = '<div class="ny-volta"><a class="btn" href="/">Voltar para o Gol do Peixe</a><a class="btn s" href="/dados/">Central de Dados do time</a></div>'

JS = '''<script>(function(){
var ATE="%s",d=document;
function dias(){var el=d.getElementById("ny-dias"),t=d.getElementById("ny-dias-t");if(!el)return;
 var fim=Date.parse(ATE+"T23:59:59-03:00"),n=Math.ceil((fim-Date.now())/864e5);
 if(n>0){el.textContent=n.toLocaleString("pt-BR");t.textContent=(n===1?"dia":"dias")+" de contrato pela frente, até %s."}}
dias();
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
fetch("/dados/central.json?t="+Math.floor(Date.now()/36e5),{cache:"no-store"}).then(function(r){return r.ok?r.json():null}).then(function(c){
 if(!c||!c.eventos)return;var g=0,a=0,am=0,vm=0,it=[];
 c.eventos.forEach(function(e){var tipo=e[4],quem=e[5],ass=e[8],obs=e[9],min=e[7]?(e[7]+"' do "+e[6]):"";
  if(tipo==="Gol"&&quem==="Neymar"){g++;it.push([e[0],"Gol",e[2],[min,obs].filter(Boolean).join(" · ")])}
  else if(tipo==="Gol"&&ass==="Neymar"){a++;it.push([e[0],"Assistência",e[2],["gol de "+quem,min,obs].filter(Boolean).join(" · ")])}
  else if(tipo==="Amarelo"&&quem==="Neymar"){am++;it.push([e[0],"Cartão amarelo",e[2],""])}
  else if(tipo==="Vermelho"&&quem==="Neymar"){vm++;it.push([e[0],"Cartão vermelho",e[2],obs||""])}});
 if(!it.length)return;
 function k(s){var p=s.split("/");return p[2]+p[1]+p[0]}
 it.sort(function(x,y){return k(y[0])<k(x[0])?-1:k(y[0])>k(x[0])?1:0});
 d.getElementById("ny-lc-s").textContent="O que o Gol do Peixe registrou do camisa 10 desde agosto, em "+c.jogos.length+" jogos do Santos.";
 d.getElementById("ny-lc-q").innerHTML=[[g,"gols"],[a,"assistências"],[am,"amarelos"],[vm,vm===1?"vermelho":"vermelhos"]].map(function(x){return"<li><strong>"+x[0]+"</strong><span>"+x[1]+"</span></li>"}).join("");
 d.getElementById("ny-lc-l").innerHTML=it.map(function(x){return"<li><time>"+esc(x[0].slice(0,5))+"</time><span><b>"+esc(x[1])+"</b> · "+esc(x[2])+(x[3]?"<small>"+esc(x[3])+"</small>":"")+"</span></li>"}).join("");
 d.getElementById("lances").hidden=false;
}).catch(function(){});
})();</script>''' % (D["contrato"]["ate"], ate_txt)

# ---------- casca ----------
s = (R / "privacidade" / "index.html").read_text(encoding="utf-8")
ini, fim = s.index("<main"), s.index("</main>") + len("</main>")
cab, rod = s[:ini], s[fim:]
old_t = re.search(r"<title>(.*?)</title>", cab).group(1)
old_d = re.search(r'<meta name="description" content="(.*?)">', cab).group(1)
cab = cab.replace(old_t, e(TIT)).replace(old_d, e(DESC))
cab = cab.replace("https://goldopeixe.com.br/privacidade/", URL)
cab = cab.replace("https://goldopeixe.com.br/og.jpg", URL + "og.jpg")
cab = cab.replace("</style>\n</head>", CSS + "</style>\n</head>", 1)
assert CSS in cab and URL in cab and "Privacidade" not in cab.split("<body>")[0], "casca mudou"
rod = rod.replace('<p><a href="/">Página inicial</a> · <a href="/privacidade/">Privacidade</a></p>',
                  '<p><a href="/">Página inicial</a> · <a href="/dados/">Central de Dados</a> · <a href="/privacidade/">Privacidade</a></p>'
                  '<p>Site independente de torcedor, sem ligação com o Santos FC nem com o jogador.</p>', 1)
rod = rod.replace("</body>", JS + '\n<script src="/extras.js?v=6" defer></script>\n</body>', 1)
corpo = ('<main id="conteudo"><div class="wrap ny">' + capa + indice + sec_pas + sec_anos + sec_art + sec_met + sec_ht
         + sec_tit + sec_lt + sec_lc + sec_ct + volta + "</div></main>")
(R / "neymar").mkdir(exist_ok=True)
(R / "neymar" / "index.html").write_text(cab + corpo + rod, encoding="utf-8")
print(f"neymar/index.html: {T['gols']} gols, {T['jogos']} jogos, {pos}º; faltam {falta_emp}/{falta_pas} para {nomes_alvo}; {falta_jogos} jogos para {D['meta_jogos']}")
