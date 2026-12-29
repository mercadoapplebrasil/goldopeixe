# goldopeixe

## Notificações (web push próprio)
- Cartão "Ative as notificações" no topo do index.html, `sw.js` e `aviso.json` na raiz. O envio é feito pelo Apps Script "Avisos Bolão Loteca" (conta Google do Vila), o mesmo do bolaoloteca e do lotoavenida; detalhes no PADRAO.md do repositório Bolaoloteca.
- TODA atualização de notícias deve publicar junto um `aviso.json` com `id` NOVO (ex.: "2026-12-06-08h"), `titulo` (ex.: "🐟 Notícias do Peixe"), `texto` (a manchete principal, uma ou duas linhas) e `url` "/". Id novo = notificação enviada em até 3 minutos. Sem notícia nova, não mexer no aviso.json.
- Dia de jogo do Santos: publicar aviso.json no início e no fim do jogo (placar), do mesmo jeito.

## Últimas (manchetes automáticas)
- Robô no GitHub: `.github/workflows/ultimas.yml` está agendado para rodar `scripts/ultimas.mjs` a cada 10 minutos (na prática o GitHub pula a maioria: em 12/2026 foram umas 5 a 8 rodadas por dia) e roda também a cada publicação no site (reserva, porque o agendamento do GitHub falha) e grava `dados/ultimas.json` (título, fonte, hora e link, do Google Notícias). Sem Claude no meio.
- O endereço `/#noticias`, usado nos avisos, abre nas Últimas (o Resumo de notícias está escondido desde 26/12).
- O bloco "Últimas" do index.html lê esse arquivo e confere de novo a cada 2 minutos. Não mexer no `dados/ultimas.json` na mão.
- Filtros no script: SIM (fala do clube), NAO (cidade de Santos, apostas), FONTES (veículos aceitos) e a regra de notícia repetida.
- O resumo escrito (AUTO:NOTICIAS, com manchete) continua sendo da atualização agendada.

## Configurar notificações (por tipo)
- O bloco <!--ntfcfg--> no fim do index.html mostra, para quem já ativou, o menu "Configurar notificações" antes do rodapé. Tipos deste site: `noticia` e `jogo`.
- O aviso.json pode levar `"tipo"`. Sem tipo, vale `noticia`. Em dia de jogo do Santos (início e placar final), publicar com `"tipo": "jogo"`, senão quem desligou as notícias fica sem o aviso do jogo.

## Especial da eleição (12 e 13/12/2026)
- Bloco `<!--eleicao-->` no topo do index.html, logo depois da frase de missão. Lê `dados/eleicao.json` e muda sozinho pela hora de Brasília: véspera, contagem até as 10h, votação aberta (10h às 17h), apuração, resultado e, no domingo 13/12, a homenagem ao eleito. Em 14/12 some sozinho.
- NÃO apagar nem editar o bloco nas atualizações de notícias. As manchetes da eleição saem sozinhas do `dados/ultimas.json`.
- Regras: candidatos sempre na ordem do número da chapa, com o mesmo espaço; só fato com fonte; nada que indique favorito antes do resultado.
- Resultado: só com divulgação oficial e fonte que traga os votos das três chapas. Preencher `resultado` em `dados/eleicao.json`: `{"vencedor": número da chapa, "votos": [{"n":1,"votos":0},{"n":2,"votos":0},{"n":3,"votos":0}], "fonte": "veículo", "url": "link", "quando": "12/12/2026 18h40", "conselho": "frase opcional sobre as cadeiras do Conselho"}`. Enquanto for `null`, o site mostra "apuração".
- Fatos do dia (opcional): lista `lances`, cada um com `h` (hora), `t` (texto), `f` (fonte) e `u` (link).

## Camisas dos craques no topo (11/12/2026)
- A camisa NEYMAR 10 fica sempre no topo. Embaixo dela entram camisas menores dos jogadores de nível estrela que renovaram ou foram contratados OFICIALMENTE (pedido do Vila; os primeiros candidatos são Gabigol e Coutinho, quando renovarem).
- Desde 28/12/2026 a lista sai do JSON `gestao-dados` (Renovações e reforços), com os campos `camisa` (número) e `apelido` (opcional). O técnico aparece de agasalho, sem número (pedido do Vila). Mostra as 6 mais recentes.
- Só entra com anúncio oficial do clube ou do jogador. Boato, "encaminhado" e "acordo verbal" não entram. Sai da lista quem deixar o clube.
- O texto "Em breve: grupo no WhatsApp" saiu do topo; o `<span class="espaco">` fica vazio (o relógio de Brasília depende dele).

## Renovações e reforços da gestão 2027-2029 (15/12/2026)

Bloco `<!--gestao-->`, logo depois de Próximo jogo e Contagem. A lista fica no JSON `gestao-dados`, entre `<!-- AUTO:GESTAO:INICIO -->` e `<!-- AUTO:GESTAO:FIM -->`:
`{"nome","funcao","tipo":"renovou"|"chegou","ate":"texto opcional","data":"AAAA-MM-DD","fonte":{"v","u"}}`.
Só entra anúncio OFICIAL do clube. A tela ordena pela data e numera na ordem da gestão (Cuca, renovado em 14/12/2026, é a 1ª). O especial "O professor fica" (`scripts/gp_cuca.py`) saiu do ar em 15/12 a pedido do Vila.

Na mesma data: Próximo jogo e Contagem subiram para logo depois das notícias, e os blocos de parceiro (Bolão Loteca e Torcedor Premiado) passaram a abrir recolhidos ("Ver mais").

## Card "Neymar fica até 2027" (21/12/2026)
- Faixa `<!--neymar-central-->` logo antes da Central do Mercado: leva para `/neymar/` e lê os números de `dados/neymar.json`. O card grande da renovação (`neymar-fica`) saiu em 23/12/2026, a pedido do Vila. NÃO apagar a faixa nas atualizações.
- Neymar também entrou na lista da gestão (3ª renovação) e está como `oficial` na Central do Mercado.

## Página /neymar/ (Central de dados do Neymar no Peixe, 22/12/2026)
- `neymar/index.html` é GERADA: edite `dados/neymar.json` e rode `python3 scripts/gp_neymar.py`. Não edite o HTML na mão. A casca (topo, rodapé, tema) é copiada de `privacidade/index.html`.
- A contagem principal é a do Santos FC (162 gols em 291 jogos em 22/12/2026). O script confere se as passagens fecham com o total e se a posição bate com a lista de artilheiros; se não fechar, ele para com erro.
- Quando o Neymar jogar ou marcar: some em `total` (gols, jogos), na 2ª passagem (`passagens[1]`), na temporada do ano (`temporadas`, criar 2027 quando começar e trocar "2025 e 2026" em `passagens[1].anos`), em `artilheiros` (linha do Neymar) e, se for Libertadores, em `libertadores`. Mude `atualizado`. Marca nova (passou alguém, 300 jogos) entra também em `linha`, com fonte.
- Hat-trick novo (3 gols ou mais num jogo): acrescentar em `hattricks` do `dados/neymar.json`, com data, jogo (mandante primeiro), competição e gols.
- O bloco "Lances de 2026" lê `dados/central.json` na hora, sozinho.
- `neymar/og.jpg` é a imagem de compartilhamento (162, 291, 9º); refazer quando os números mudarem bastante.
- Sem foto do jogador e sem escudo: só a camisa desenhada do topo do site.

## Calendário dos jogos para assinar (29/12/2026)
- `santos.ics` é GERADO: edite `dados/jogos.json` e rode `python3 scripts/gp_agenda.py`, que também refaz o bloco AUTO:AGENDA do index.html.
- O cartão `<!--calendario-->` (depois do Próximo jogo) e o Portal Santista apontam para esse mesmo arquivo. Não mudar o nome nem o endereço: quem assinou perde a atualização.
- O `id` de cada jogo não muda nunca. Só o time principal masculino entra.
