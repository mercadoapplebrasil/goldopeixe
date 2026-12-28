// Últimas do Santos: manchetes do Google Notícias, gravadas em dados/ultimas.json.
// Roda sozinho no GitHub (workflow ultimas.yml), a cada 10 minutos. Só título, fonte, hora e link para a matéria.
import { readFile, writeFile } from 'node:fs/promises';

const UA = 'Mozilla/5.0 (compatible; goldopeixe-ultimas/1.0; +https://goldopeixe.com.br)';
const ARQ = 'dados/ultimas.json';
const BUSCAS = ['"Santos FC"', 'Santos Peixe Vila Belmiro', 'Santos Neymar', 'Santos futebol contratação OR reforço OR técnico OR eleição'];
const JANELA_H = 48, MAX = 20;
// o título precisa falar do clube; e não pode ser de outro "Santos"
const SIM = /\b(santos|peixe|alvinegro praiano|vila belmiro|neymar|gabigol|sereias da vila|cuca)\b/i;
const NAO = /\b(porto de santos|baixada santista|prefeitura|c[âa]mara de santos|santos dumont|dos santos|silva santos|santos laguna|todos os santos|santos juliana|juan manuel santos|pra[çc]a|bairro|morador(es)?|cidade de santos|em santos$|pol[ií]cia|acidente|chuva|praia|tr[âa]nsito|bet365|palpites?|odds|onde assistir|escala[çc][ãa]o prov[áa]vel)\b/i;
// Nilton Santos é o estádio do Botafogo: o nome sai do título antes de conferir se a notícia fala do clube
const ESTADIO = /\bn[ií]lton santos\b/gi;
const falaDoClube = t => SIM.test(t.replace(ESTADIO, ' '));
const FONTES = /^(ge|globoesporte|uol|lance!?|gazeta esportiva|terra|espn|espn brasil|a tribuna|di[áa]rio do peixe|cnn brasil|trivela|goal|placar|santos fc|santos futebol clube|meu peixe|estad[ãa]o|folha|folha de s\.paulo|r7|band|bandsports|itatiaia|o globo|extra|metr[óo]poles|veja|jovem pan|torcedores\.com|bolavip brasil|somos f[ãa]nb?oys|90min|onefootball|tnt sports|sportv|gazeta do povo|correio braziliense|o tempo|superesportes|goal\.com|ge\.globo\.com|uol esporte|yahoo esportes|transfermarkt|netflu|esporte news mundo|central do timão|portal do santista|santista roxo|bnews|ig esporte|sport witness|as|marca|ole|sbt news|rede tv|redetv!|poder360|exame|istoé|isto[ée] dinheiro|infomoney|máquina do esporte|m[áa]quina do esporte)$/i;

const desfaz = s => s.replace(/<!\[CDATA\[(.*?)\]\]>/gs, '$1').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&nbsp;/g, ' ').trim();
const tag = (x, t) => { const m = x.match(new RegExp(`<${t}[^>]*>([\\s\\S]*?)</${t}>`)); return m ? desfaz(m[1]) : ''; };
const PARADAS = new Set(['santos','para','com','que','por','uma','dos','das','sobre','apos','contra','pelo','pela','mais','como','seu','sua','deve','diz','fica','ser','tem','vai','nao','ate','sao']);
// tira o acento antes do resto; sem isso "técnico" virava "te" + "cnico"
const palavras = t => new Set(t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter(w => w.length > 2 && !PARADAS.has(w)));
// mesma notícia em outro veículo: metade ou mais das palavras em comum com uma manchete já escolhida
const repetida = (a, lista) => lista.some(b => { let n = 0; for (const w of a) if (b.has(w)) n++; return n / Math.min(a.size, b.size) >= 0.5; });

async function busca(q) {
  const url = `https://news.google.com/rss/search?q=${encodeURIComponent(`${q} when:2d`)}&hl=pt-BR&gl=BR&ceid=BR:pt-419`;
  const r = await fetch(url, { headers: { 'User-Agent': UA, Accept: 'application/rss+xml, application/xml, text/xml' }, signal: AbortSignal.timeout(30000) });
  if (!r.ok) throw new Error(`Google Notícias respondeu ${r.status}`);
  const xml = await r.text();
  return [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].map(m => {
    const x = m[1]; const fonte = tag(x, 'source'); let t = tag(x, 'title');
    if (fonte && t.endsWith(' - ' + fonte)) t = t.slice(0, -(fonte.length + 3)).trim();
    return { t, f: fonte, u: tag(x, 'link'), q: new Date(tag(x, 'pubDate')).toISOString() };
  });
}

let todos = [], falhas = 0;
for (const q of BUSCAS) { try { todos.push(...await busca(q)); } catch (e) { falhas++; console.log('falhou:', q, e.message); } }
if (falhas === BUSCAS.length) { console.log('Nenhuma busca respondeu; mantendo o arquivo.'); process.exit(0); }

const limite = Date.now() - JANELA_H * 3600e3, vistos = [], itens = [];
todos.sort((a, b) => b.q.localeCompare(a.q));
for (const i of todos) {
  if (!i.t || !i.u || !i.f || i.t.length < 25 || i.t.length > 170) continue;
  if (new Date(i.q) < limite || new Date(i.q) > Date.now() + 600e3) continue;
  if (!falaDoClube(i.t) || NAO.test(i.t) || !FONTES.test(i.f)) continue;
  const k = palavras(i.t); if (k.size < 3 || repetida(k, vistos)) continue; vistos.push(k);
  itens.push(i); if (itens.length >= MAX) break;
}
if (itens.length < 3) { console.log(`Só ${itens.length} manchetes passaram no filtro; mantendo o arquivo.`); process.exit(0); }

let antes = null; try { antes = JSON.parse(await readFile(ARQ, 'utf8')); } catch {}
const igual = antes && JSON.stringify(antes.itens) === JSON.stringify(itens);
if (igual) { console.log('Sem manchete nova.'); process.exit(0); }
await writeFile(ARQ, JSON.stringify({ atualizado: new Date().toISOString(), itens }, null, 1) + '\n');
console.log(`${itens.length} manchetes gravadas. Mais nova: ${itens[0].t} (${itens[0].f})`);
