# goldopeixe

## Notificações (web push próprio)
- Cartão "Ative as notificações" no topo do index.html, `sw.js` e `aviso.json` na raiz. O envio é feito pelo Apps Script "Avisos Bolão Loteca" (conta Google do Vila), o mesmo do bolaoloteca e do lotoavenida; detalhes no PADRAO.md do repositório Bolaoloteca.
- TODA atualização de notícias deve publicar junto um `aviso.json` com `id` NOVO (ex.: "2026-12-06-08h"), `titulo` (ex.: "🐟 Notícias do Peixe"), `texto` (a manchete principal, uma ou duas linhas) e `url` "/". Id novo = notificação enviada em até 3 minutos. Sem notícia nova, não mexer no aviso.json.
- Dia de jogo do Santos: publicar aviso.json no início e no fim do jogo (placar), do mesmo jeito.

## Últimas (manchetes automáticas)
- Robô no GitHub: `.github/workflows/ultimas.yml` roda `scripts/ultimas.mjs` a cada 10 minutos e também a cada publicação no site (reserva, porque o agendamento do GitHub falha) e grava `dados/ultimas.json` (título, fonte, hora e link, do Google Notícias). Sem Claude no meio.
- O bloco "Últimas" do index.html lê esse arquivo e confere de novo a cada 2 minutos. Não mexer no `dados/ultimas.json` na mão.
- Filtros no script: SIM (fala do clube), NAO (cidade de Santos, apostas), FONTES (veículos aceitos) e a regra de notícia repetida.
- O resumo escrito (AUTO:NOTICIAS, com manchete) continua sendo da atualização agendada.

## Configurar notificações (por tipo)
- O bloco <!--ntfcfg--> no fim do index.html mostra, para quem já ativou, o menu "Configurar notificações" antes do rodapé. Tipos deste site: `noticia` e `jogo`.
- O aviso.json pode levar `"tipo"`. Sem tipo, vale `noticia`. Em dia de jogo do Santos (início e placar final), publicar com `"tipo": "jogo"`, senão quem desligou as notícias fica sem o aviso do jogo.
