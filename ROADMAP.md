# Roadmap · Gol do Peixe · goldopeixe.com.br

Site de torcedor do Santos: notícias com fonte, jogos, agenda e contagens.

Atualizado em 09/12/2026. Rotina, padrões e notificações: ver PADRAO.md no repositório Bolaoloteca.

## Feito
- [x] Atualização das notícias pela rotina (uma vez por dia, por volta das 8h10, só nas áreas AUTO do index.html)
- [x] Modo claro (padrão) e escuro; botão de atualizar no modo app
- [x] Notificações: cartão no topo, sw.js e aviso.json (05/12)
- [x] Item "Notificações" no menu, com painel para ligar, escolher os tipos e desligar (10/12)
- [x] A rotina de notícias publica o aviso.json quando entra notícia ainda não avisada, das 8h às 22h (09/12)
- [x] SEO: título descritivo, h1, WebSite em dados estruturados (05/12)
- [x] Search Console verificado e sitemap enviado (05/12)
- [x] Padrão dos sites (09/12): ícones completos, manifest, link de pular para o conteúdo, cor da barra do navegador por tema, página de Privacidade (link no rodapé) e 404 no visual do site
- [x] Acessibilidade conferida (axe) nos dois modos de cor, em celular e computador: sem violação (09/12)
- [x] Kit de identidade visual (09/12) no Drive › DESENVOLVEDOR › SITES › Gol do Peixe
- [x] Rodapé menor (09/12), com os marcadores AUTO:DATA intactos
- [x] **Versão 1.0 (10/12/2026): lançamento público.** O número da versão fica no rodapé; mudança grande daqui pra frente vira 1.1, 1.2…

## Próximos (em ordem)
- [ ] Página por notícia ou por jogo, para o Google ter o que indexar além da home

## Depois
- [ ] Notificação de jogo do Santos (início, gol, fim) usando o mesmo script da Loteca
- [ ] Grupo de WhatsApp e monetização (afiliados)

## Checklist de toda mudança
- git pull --rebase antes de editar e antes de publicar (mais de uma sessão mexe nos sites).
- Conferir em tela de celular, nos dois modos de cor, e sem erro no console.
- Página nova: link no rodapé quando fizer sentido e entrada no sitemap.xml. Se ela coletar ou mandar algo para fora, atualizar a Privacidade (fonte/sites/paginas_apoio.py no repositório Bolaoloteca).
- Atualizar o lastmod do sitemap.xml quando mudar conteúdo.
- Marcar aqui o que foi feito.
