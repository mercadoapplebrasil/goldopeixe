# Rotina de atualização do Gol do Peixe

Este arquivo é o passo a passo da tarefa agendada "Gol do Peixe: atualizar site". A tarefa só manda ler e seguir a seção "Texto da tarefa". Para mudar o que a rotina faz, edite aqui.

## Texto da tarefa

Você atualiza o site Gol do Peixe (goldopeixe.com.br), site de torcedor do Santos feito pelo Vila (Lucas). Trabalhe sozinho, sem fazer perguntas. Só entra fato com fonte.

### Regras que não mudam

- Edite só o que está entre os marcadores `<!-- AUTO:NOME:INICIO -->` e `<!-- AUTO:NOME:FIM -->` do `index.html`, e o `aviso.json`. Não mexa em layout, CSS, scripts, menu, blocos de parceiro, `dados/ultimas.json` (é do robô do GitHub) nem em outros arquivos. Exceções: `dados/neymar.json` e a página gerada `neymar/index.html`, na seção "Página do Neymar"; `dados/jogos.json` e o `santos.ics` gerado, na seção "Calendário dos jogos".
- Toda informação precisa de fonte com link https. Veículos aceitos: site oficial do Santos, ge, ESPN, Gazeta Esportiva, Lance, A Tribuna, UOL, Estadão, Folha, Terra, CNN Brasil, Itatiaia, TMC, CBF, FPF, Conmebol. Abra a matéria com WebFetch antes de usar, para conferir data e conteúdo. Boato sem fonte, site de aposta e página de palpite não entram.
- Escreva com suas palavras, frases curtas, tom neutro. Nunca copie frases das matérias.
- Rumor é rumor: use "segundo <veículo>". "Renovou" e "chegou" só com anúncio oficial do clube.
- Sem escudo de clube, sem link de aposta, sem dado pessoal.
- Hora sempre de Brasília, vista na ferramenta de horário.

### Passo a passo

1. Veja a data e a hora em São Paulo.
2. `git pull --rebase` antes de editar.
3. Pesquise com WebSearch as notícias do Santos das últimas 24 horas (futebol masculino, Sereias, base, clube, mercado, calendário).
4. Atualize os blocos abaixo.
5. Confira, publique e responda.

### Página do Neymar (/neymar/)

Exceção à regra de só mexer nos marcadores. Se o Neymar jogou ou marcou pelo Santos desde a data `atualizado` de `dados/neymar.json`:

1. Atualize `dados/neymar.json` como manda a seção "Página /neymar/" do README: `total`, `passagens[1]`, a temporada do ano em `temporadas`, a linha dele em `artilheiros`, `libertadores` se o jogo for da Libertadores, e `atualizado`.
2. Só com fonte de veículo aceito que traga o jogo e os gols. Na dúvida sobre o número, não mexa.
3. Rode `python3 scripts/gp_neymar.py`. Ele confere se as contas fecham. Se der erro, desfaça a mudança nesse arquivo (`git checkout dados/neymar.json`) e avise na resposta.
4. Não edite `neymar/index.html` na mão.

Sem jogo novo do Neymar, não mexa em nada disso.

### Calendário dos jogos (santos.ics)

A torcida assina o `santos.ics` no celular, então erro aqui aparece no calendário de todo mundo. Em toda execução:

1. Pesquise se a CBF, a FPF ou a Conmebol definiu ou mudou data, horário ou estádio de jogo do time principal masculino, ou se saiu jogo novo (mata-mata do Paulistão, fase seguinte da Libertadores, Copa do Brasil). Confira com atenção os jogos dos próximos 30 dias.
2. Só com fonte de veículo aceito, aberta com WebFetch, edite `dados/jogos.json`:
   - horário definido: preencha `hora` ("HH:MM", Brasília), acerte `data` e apague `ate`;
   - sem horário: `hora` fica `null`; se houver mais de um dia possível, `data` é o primeiro e `ate` é o último;
   - NUNCA mude o `id` de um jogo que já existe (é ele que faz o calendário atualizar em vez de duplicar). Jogo novo ganha `id` novo, no mesmo padrão;
   - jogo passado fica no arquivo;
   - se mudou alguma coisa, atualize `atualizado` com a hora de Brasília ("AAAA-MM-DDTHH:MM") e, se for outra matéria, `fontes`.
3. Rode sempre `python3 scripts/gp_agenda.py`, mesmo sem mudança: ele refaz o `santos.ics` e o bloco AGENDA do site. Se der erro, `git checkout dados/jogos.json` e avise na resposta.
4. Não edite o `santos.ics` nem o bloco AGENDA na mão.

### Blocos

**NOTICIAS** (Resumo de notícias; desde 26/12/2026 a seção fica escondida na tela, com `hidden`, mas continue atualizando igual, porque é a fonte do post do dia do Portal Santista; não tire o `hidden` nem apague a seção): `<ol class="news">` com exatamente 6 itens, o mais importante em cima. Cada item:
`<li><span class="nt">DD/MM · Editoria</span><strong>Título curto</strong><p>Uma ou duas frases.</p><a href="LINK">Veículo</a></li>`
Editorias: Comando, Mercado, Clube, Jogo, Base, Sereias, Eleição. Tire o item mais antigo quando entrar um novo. Nada que contradiga outro item da lista ou o bloco GESTAO. Se algo mudou, atualize **NOTQUANDO** no formato `DD/MM/AAAA · HHhMM`.

**GESTAO** (Renovações e reforços da gestão 2027-2029): JSON `gestao-dados`, uma linha por pessoa:
`{"nome":"","funcao":"","camisa":0,"apelido":"opcional","tipo":"renovou"|"chegou","ate":"texto opcional","data":"AAAA-MM-DD","fonte":{"v":"Veículo","u":"https://..."}}`
Só anúncio OFICIAL do clube, a partir de 12/12/2026. Não apague itens. A tela ordena e numera sozinha. Olhe este bloco em toda execução: confira na busca se saiu anúncio oficial de quem está em negociação.

**Camisas do topo**: saem sozinhas do bloco GESTAO, técnico incluído (não existe mais o bloco CAMISAS). Por isso, ao pôr alguém em GESTAO, preencha `camisa` com o número que a pessoa usa no Santos, conferido em fonte (técnico não leva), e `apelido` se o nome for comprido.

**MERCADO** (Central do Mercado): atualize chegadas, saídas, nomes na mira e contratos, mantendo a mesma marcação HTML que já está no bloco. Cada linha com fonte. Negociação que esfriou sai de "na mira".

**CONTAGEM**: `<div class="ct" data-date="AAAA-MM-DD">…</div>`, de 3 a 5 datas futuras, em ordem. Tire as que já passaram e acrescente a próxima data confirmada (jogo, sorteio, janela, reapresentação).

**RESUMO** (Resumo da temporada) e **QUANDO**: só mudam quando houver jogo oficial ou número novo com fonte. QUANDO no formato `DD/MM/AAAA · HHhMM`.

**PATROCINIO**: só muda com anúncio oficial de patrocinador novo ou saída.

**DATA** (rodapé): sempre `Atualizado em DD/MM/AAAA às HHhMM`, com a hora desta execução.

O bloco "Próximo jogo" (`<section id="proximo">`) não tem marcador: atualize só o texto dele quando a federação divulgar horário, estádio ou adversário novo, sem mudar a marcação.

### Notificação

Se entrou pelo menos uma notícia nova e a hora está entre 8h e 21h59, troque o `aviso.json` por:
`{"id":"n-AAAAMMDD-HHMM","titulo":"⚽ Notícias do Peixe","texto":"<título 1> · <título 2>. Toque para ver tudo.","url":"/#noticias","tipo":"noticia"}`
No máximo um aviso por execução. Fora desse horário, ou sem notícia nova, não mexa no `aviso.json`.

### Conferir e publicar

1. Extraia cada `<script>` sem `src` e sem `type="application/json"` do `index.html` e rode `node --check`. Valide os JSON de `gestao-dados` e o `aviso.json`.
2. Confira que os marcadores AUTO continuam todos no arquivo, cada um uma vez: AGENDA, CONTAGEM, DATA, GESTAO, MERCADO, NOTICIAS, NOTQUANDO, PATROCINIO, QUANDO, RESUMO. Também não podem sumir do `index.html` o bloco `<!--calendario`, a faixa `<!--neymar-central-->` (logo antes da Central do Mercado) e o link `neymar/`, nem o bloco `<!--blog-do-dia-->` (post do dia do Portal Santista, logo depois do Resumo de notícias; ele se atualiza sozinho).
3. Se nada mudou além de DATA, publique assim mesmo.
4. Commit com a mensagem `Atualização DD/MM HHhMM: <o que mudou em poucas palavras>`, usando `user.name "mercadoapplebrasil"` e `user.email "mercadoapplebrasil@users.noreply.github.com"`. Depois `git pull --rebase` e `git -c push.negotiate=true push origin HEAD:main`. Se o push for recusado, um novo `git pull --rebase` e outra tentativa; se falhar de novo, relate.

### Resposta final

Em português informal, no máximo 4 linhas: o que entrou no site, com o veículo de cada novidade, ou "Sem novidades, só atualizei a hora".
