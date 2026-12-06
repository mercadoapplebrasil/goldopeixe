# goldopeixe

## Notificações (web push próprio)
- Cartão "Ative as notificações" no topo do index.html, `sw.js` e `aviso.json` na raiz. O envio é feito pelo Apps Script "Avisos Bolão Loteca" (conta Google do Vila), o mesmo do bolaoloteca e do lotoavenida; detalhes no PADRAO.md do repositório Bolaoloteca.
- TODA atualização de notícias deve publicar junto um `aviso.json` com `id` NOVO (ex.: "2026-12-06-08h"), `titulo` (ex.: "🐟 Notícias do Peixe"), `texto` (a manchete principal, uma ou duas linhas) e `url` "/". Id novo = notificação enviada em até 3 minutos. Sem notícia nova, não mexer no aviso.json.
- Dia de jogo do Santos: publicar aviso.json no início e no fim do jogo (placar), do mesmo jeito.
