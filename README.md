# Fiscaliza Bonfim

O que os vereadores de Senhor do Bonfim-BA pedem pelo seu bairro, rua ou povoado — só com dados oficiais.

Desenvolvido por André Luís Miranda.

## Fonte oficial

- **Câmara Municipal de Senhor do Bonfim** — pautas (Expediente e Ordem do Dia) e resumos das sessões: https://www.camarasenhordobonfim.ba.gov.br/
- **Portal de transparência da Câmara** — licitações, contratos e aditivos: https://portal.io.org.br/ba/camarasenhordobonfim/

Cada proposição exibida linka a publicação oficial de onde foi coletada.

## Cobertura desta versão

- Mandato atual, de janeiro de 2025 a 21/12/2026, no que a Câmara publicou: **696 proposições** (350 de 2025 e 346 de 2026) — 442 pedidos de melhoria, 120 homenagens, 95 propostas de lei, 5 cobranças e 34 outros.
- Lacunas de publicação declaradas na página: sem pauta/resumo localizado de janeiro a 10/03/2025, entre 10/12/2025 e 25/02/2026 e de 11 a 21/12/2026.
- Classificação automática, com margem de erro declarada. Mesma proposição em pauta e resumo conta uma única vez, pela primeira aparição.
- Dinheiro (janeiro de 2025 a 21/12/2026, coletado item a item do portal de transparência): **356 licitações** (281 em 2025 e 75 em 2026, 342 dispensas; valores estimados somam R$ 3.477.568,25, soma nossa, com valor homologado publicado como R$ 0,00), **39 contratos únicos** (31 em 2025 e 8 em 2026; valores assinados somam R$ 1.851.643,42; a lista oficial traz 44 registros, dos quais 5 são termos de rescisão de contratos já contados — correção de 21/12/2026: a contagem anterior somava as rescisões junto, chegando a R$ 1.975.298,42) e **19 aditivos** (16 em 2025 e 3 em 2026). Valor de contrato é o valor assinado, não prova de pagamento: despesas/pagamentos, folha, diárias, receitas e orçamento estão vazios ou zerados no portal, e a página declara isso.

## Lacunas declaradas (não inventamos dado)

- **Pauta não é aprovação nem presença.** Expediente/Ordem do Dia é a pauta prévia da sessão.
- A Câmara não publica, nas fontes conferidas em 21/12/2026, lista de presença nem boletim de votação nominal preenchidos. "Aprovado por unanimidade dos presentes" não é placar.
- Fotos dos cartões: site oficial da Câmara (fichas e página de vereadores). A de Josemário Rocha, ainda sem ficha na Câmara, é a foto oficial de candidatura de 2024 publicada pelo TSE (resultados.tse.jus.br). Todos os 17 cartões têm foto desde 21/12/2026.
- Mesma régua para todos os vereadores, de todos os partidos. Sem nota, sem opinião: só o dado oficial, com link para a fonte.

## Como atualizar

- Páginas publicadas pelo GitHub Pages a partir da branch `main`, uma por seção: `index.html` (início), `vereadores.html`, `termometro.html`, `dinheiro.html`, `diarias.html`, `funcionarios.html` (funcionários + organograma) e `transparencia.html`. Âncoras antigas da página única (ex.: `/#termometro`) redirecionam para a página correspondente.
- A verificação de pautas novas da Câmara é diária; coleta incompleta ou estranha não republica o site: fica a última versão boa no ar.

## Achou um erro?

Abra uma issue neste repositório. Se a Câmara corrigir o registro oficial, o número daqui muda na atualização seguinte.

Projeto do Portal do Piemonte / Rede PNI de Comunicação.

## Termômetro das redes

Clima nos comentários públicos do Instagram sobre cada vereador, janela móvel de 90 dias (primeira rodada: 22/09 a 21/12/2026, coleta em 21/12/2026). Entram posts de terceiros que citam o vereador; comentários no perfil do próprio vereador ficam fora. Cada comentário lido é classificado como positivo, neutro ou negativo; percentual só com pelo menos 10 comentários classificados, sem ranking. **Não é pesquisa de opinião nem mede aprovação da cidade: mede o que comentou quem comentou.**

Rodada de 21/12/2026 com comentários lidos um a um: 15 cartões (incluídos Anna Bonfim e Josemário Rocha, o Dr. Marinho); percentuais publicados para Ary Urbano, Babão, Cleiton Vieira, Idailton Galeguinho, Josemário Rocha e Weslen Aquino; os demais sem amostra suficiente no período. Jeorge Catatau e Netinho do Táxi não entram no Termômetro por não serem mais vereadores, mas permanecem no restante da página.

## Demandas recorrentes — ver pedidos e cobrar

Os cartões de locais com pedidos repetidos abrem um popup com os pedidos um por um (ementa, categoria, data, número, autor e link para a publicação oficial) e um bloco "Cobre uma resposta": mensagem pronta e editável para o vereador que mais pediu para aquele local, com envio por e-mail, compartilhamento no WhatsApp (grupo do bairro) e copiar mensagem.

Contatos usados são somente os publicados nas fichas oficiais dos vereadores no site da Câmara, conferidas em 21/12/2026. Só três fichas publicam e-mail/telefone: Cleiton Vieira, Biro Biro e Jeorge Catatau (este último apenas para pedidos históricos). Para os demais, a página declara que a Câmara não divulga e-mail nem WhatsApp do gabinete na ficha oficial — nenhum número é inventado e nenhum contato pessoal de rede social é usado. WhatsApp de gabinete não é divulgado em nenhuma ficha conferida; o botão de WhatsApp compartilha a mensagem para o grupo do bairro.

## Prioridades da atuação legislativa — popup por categoria

Ao tocar em um grupo (pedidos de melhoria nos bairros, homenagens, propostas de lei, perguntas e cobranças e outros), abre um popup com cabeçalho na cor da categoria, filtros em pílulas por subcategoria e a lista de cartões da mais recente para a mais antiga, cada um com ementa, subcategoria, data, tipo/número, autor e link para a publicação oficial.

As subcategorias são automáticas: nos pedidos de melhoria, pelo tema já classificado; nas demais categorias, por palavras-chave da ementa. A soma das subcategorias fecha com o total de cada categoria (442 + 120 + 95 + 5 + 34 = 696). Não há selo de "aprovado": a página não tem esse dado item a item, e estar na pauta não prova aprovação.

## Datas de conferência por painel

Cada painel informa as datas específicas das fontes consultadas, sem selo de “ao vivo”. Atualize o texto de `#liveWhen`, a data de cobertura e os cartões da página inicial quando as respectivas fontes forem conferidas, inclusive se não houver novos registros. O Termômetro usa a data de conferência indicada no seu texto introdutório. A constante antiga `ULTIMA_CONFERENCIA` não representa a atualização de todas as fontes.

## Precisão editorial

Subsídios calculados pela legislação são estimativas, não pagamentos comprovados. Contratos firmados são registrados pelo valor assinado, que não prova pagamento. Demandas repetidas não comprovam que o problema continue sem solução. Quantidade de proposições não mede isoladamente desempenho legislativo. Cada RGF apresenta despesa com pessoal acumulada em 12 meses (art. 18, § 2º, da LRF); não some os quadrimestres, pois as janelas se sobrepõem.

O refinamento visual compartilhado está em `refino.css`. Preserve links, âncoras, dados e documentos originais durante atualizações.

## Backup dos dados

Cópias datadas do que foi coletado das fontes oficiais ficam em [`backups/`](backups/), uma subpasta por coleta, com a página publicada, os dados estruturados, um resumo com contagens e a lista de fontes. É a preservação do dado público: se algo sair do ar ou mudar na fonte, a cópia do que foi coletado continua aqui, com fonte e data. Cópias antigas nunca são apagadas nem sobrescritas; toda atualização com mudança gera uma cópia nova. Detalhes e regras em [`backups/README.md`](backups/README.md).

## Fase 2 — Para onde vai o dinheiro da Câmara?

Publicada em 21/12/2026, com aprovação de Andre: registro factual de contratos, fornecedores, modalidades, aditivos e transparência, com painel da Lei nº 14.133/2021 em linguagem simples, fichas de fornecedores com links oficiais e a explicação de que contrato assinado não significa dinheiro pago. Números reconciliados dos registros oficiais coletados em 21/12/2026: 356 procedimentos, 39 contratos únicos somando R$ 1.851.643,42, 19 aditivos, 33 fornecedores. Sem seções de destaque para fornecedor ou tema específico: todos os contratos aparecem nas fichas gerais e na lista completa, na mesma régua.
