# Gol do Peixe (goldopeixe.com.br)

Site de torcedor do Santos. Site estático no GitHub Pages, branch `main`, pasta raiz. Detalhes: `README.md` e `ROADMAP.md`.

## Aqui
- Atualização diária: siga o `ROTINA.md` e mexa só entre os marcadores `AUTO`. Veículos aceitos: `FONTES.md`.
- `dados/ultimas.json` é do robô `ultimas.yml`: não editar à mão.
- São GERADOS: `neymar/index.html` (`dados/neymar.json` + `scripts/gp_neymar.py`) e `santos.ics` (`dados/jogos.json` + `scripts/gp_agenda.py`). O endereço do `santos.ics` nunca muda.
- Renovação ou contratação só com anúncio oficial do clube, e camisa no topo também. Sem escudo de clube e sem link de aposta.
- `id` novo no `aviso.json` dispara notificação para quem ativou. Só publicar quando houver novidade.

## Regras de todos os sites
- Textos em português do Brasil. Na tela, escreva "notificação", nunca "aviso".
- `git pull --rebase` antes de editar e antes do push: há robôs e tarefas publicando nos repositórios. Nada de comando destrutivo no git.
- Só entra informação com fonte. Nada de segredo, senha ou dado de cliente aqui: o repositório é público.
- Mudou visual ou código: abrir em 375 e 414 px, no claro e no escuro, sem rolagem lateral, sem erro de JavaScript e sem imagem quebrada. Depois do push, conferir se o GitHub Pages publicou.
- Não apagar `CNAME`, `google5dd4744fd3b29297.html` (Search Console) nem os ícones da raiz.
- Padrão completo: `.github/PADRAO-SITES.md` no repositório lotoavenida e `PADRAO.md` no Bolaoloteca (é de lá, em `fonte/`, que sai o `extras.js` de todos).
