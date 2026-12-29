#!/usr/bin/env python3
"""Gera santos.ics (calendário que a torcida assina) e a Agenda do index.html a partir de dados/jogos.json.
Confere tudo antes de gravar; se algo não fechar, para com erro e não muda nada."""
import html, json, re, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRT = timezone(timedelta(hours=-3))
SITE = "https://goldopeixe.com.br/"
NA_TELA = 12


def carrega():
    d = json.loads((RAIZ / "dados/jogos.json").read_text("utf-8"))
    vistos, jogos = set(), d["jogos"]
    if not jogos:
        sys.exit("ERRO: lista de jogos vazia")
    for j in jogos:
        i = j.get("id", "?")
        try:
            if not re.fullmatch(r"[a-z0-9-]+", i) or i in vistos:
                raise ValueError("id inválido ou repetido")
            vistos.add(i)
            if (j["mandante"] == "Santos") == (j["visitante"] == "Santos"):
                raise ValueError("o Santos tem que estar em um dos lados")
            if not j["comp"] or not j["fase"]:
                raise ValueError("falta competição ou fase")
            j["_ini"] = date.fromisoformat(j["data"])
            j["_fim"] = date.fromisoformat(j.get("ate") or j["data"])
            if not 0 <= (j["_fim"] - j["_ini"]).days <= 7:
                raise ValueError("'ate' fora do lugar")
            if j["hora"]:
                if j.get("ate"):
                    raise ValueError("jogo com hora não leva 'ate'")
                j["_hora"] = datetime.strptime(j["hora"], "%H:%M").time()
        except (KeyError, ValueError, TypeError) as e:
            sys.exit(f"ERRO no jogo {i}: {e!r}")
    jogos.sort(key=lambda j: (j["data"], j["hora"] or ""))
    d["_quando"] = datetime.fromisoformat(d["atualizado"]).replace(tzinfo=BRT)
    return d


def esc(t):
    return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def dobra(linha):
    """Linha de no máximo 75 bytes, como pede o formato, sem cortar letra acentuada."""
    partes, atual, tam = [], "", 0
    for c in linha:
        n = len(c.encode())
        if tam + n > 74:
            partes.append(atual)
            atual, tam = " ", 1
        atual, tam = atual + c, tam + n
    return "\r\n".join(partes + [atual])


def utc(dt):
    return dt.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def ics(d):
    selo = utc(d["_quando"])
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Gol do Peixe//Jogos do Santos//PT-BR",
         "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "NAME:Jogos do Santos", "X-WR-CALNAME:Jogos do Santos",
         "X-WR-TIMEZONE:America/Sao_Paulo", "X-WR-CALDESC:" + esc("Jogos do Santos, por Gol do Peixe. Site de torcedor, sem vínculo com o clube."),
         "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H"]
    for j in d["jogos"]:
        nome = f"{j['mandante']} x {j['visitante']}"
        texto = f"{j['comp']} 2027, {j['fase']}."
        L += ["BEGIN:VEVENT", f"UID:{j['id']}@goldopeixe.com.br", f"DTSTAMP:{selo}", f"LAST-MODIFIED:{selo}"]
        if j["hora"]:
            ini = datetime.combine(j["_ini"], j["_hora"], BRT)
            L += [f"DTSTART:{utc(ini)}", f"DTEND:{utc(ini + timedelta(hours=2))}"]
            texto += " Data e horário podem mudar."
        else:
            falta = "data a confirmar" if j["_fim"] > j["_ini"] else "horário a confirmar"
            nome += f" ({falta})"
            L += [f"DTSTART;VALUE=DATE:{j['_ini']:%Y%m%d}", f"DTEND;VALUE=DATE:{j['_fim'] + timedelta(days=1):%Y%m%d}"]
            texto += " Dia e horário exatos ainda não foram divulgados."
        L += ["SUMMARY:" + esc(nome), "DESCRIPTION:" + esc(texto + "\nGol do Peixe: " + SITE), "TRANSP:TRANSPARENT"]
        if j.get("local"):
            L.append("LOCATION:" + esc(j["local"]))
        L.append("END:VEVENT")
    return "\r\n".join(map(dobra, L + ["END:VCALENDAR"])) + "\r\n"


def agenda(d):
    hoje = datetime.now(BRT).date()
    prox = [j for j in d["jogos"] if j["_fim"] >= hoje][:NA_TELA]
    h = ['    <ul class="list">']
    for j in prox:
        if j["hora"]:
            q = j["hora"].replace(":", "h").removesuffix("00")
        elif j["_fim"] > j["_ini"]:
            q = f"entre {j['_ini']:%d/%m} e {j['_fim']:%d/%m}, a confirmar"
        else:
            q = "horário a confirmar"
        c = " · ".join(filter(None, [f"{j['comp']}, {j['fase']}", q, j.get("local")]))
        h.append(f'      <li data-date="{j["data"]}"><span class="d num">{j["_ini"]:%d/%m}</span><span class="m">'
                 f'{html.escape(j["mandante"])} x {html.escape(j["visitante"])}<span class="c">{html.escape(c)}</span></span></li>')
    fontes = ", ".join(f'<a href="{html.escape(f["u"])}">{html.escape(f["v"])}</a>' for f in d["fontes"])
    h += ["    </ul>", f'    <p class="sub">Horários de Brasília, sujeitos a mudança. A lista completa está no <a href="#calendario">calendário para assinar</a>. Fontes: {fontes}.</p>']
    return "\n".join(h)


def main():
    d = carrega()
    cal, pag = ics(d), (RAIZ / "index.html").read_text("utf-8")
    novo, n = re.subn(r"(<!-- AUTO:AGENDA:INICIO -->\n).*?(<!-- AUTO:AGENDA:FIM -->)",
                      lambda m: m[1] + agenda(d) + "\n" + m[2], pag, flags=re.S)
    if n != 1:
        sys.exit("ERRO: marcador AUTO:AGENDA sumiu ou está repetido no index.html")
    (RAIZ / "santos.ics").write_bytes(cal.encode())
    (RAIZ / "index.html").write_text(novo, "utf-8")
    print(f"OK: {len(d['jogos'])} jogos no santos.ics")


if __name__ == "__main__":
    main()
