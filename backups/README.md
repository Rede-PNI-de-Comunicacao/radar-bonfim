# Backup dos dados — Fiscaliza Bonfim

Esta pasta guarda cópias datadas do que o Fiscaliza Bonfim coletou das fontes oficiais, para preservar dado público: se uma pauta, um resumo, uma licitação, um contrato ou uma ficha sair do ar ou for alterado na fonte, fica aqui a cópia do que foi coletado, com a fonte e a data da coleta.

## Como está organizado

Uma subpasta por coleta, nomeada pela data: `backups/AAAA-MM-DD/`, contendo:

- `index.html` — cópia exata da página publicada naquela data (com as fotos embutidas).
- `dados.json` — dados estruturados embutidos na página: proposições, licitações, contratos, aditivos, vereadores, contatos oficiais publicados e o Termômetro das redes só em agregados.
- `resumo.json` — contagens, cobertura, fontes e a impressão digital (SHA-256) do `index.html` da cópia.
- `fontes.md` — lista das URLs oficiais coletadas, com data/hora da cópia e o que cada fonte continha em resumo.

## Regras

- **Toda atualização ou conferência com mudança gera uma cópia datada nova** nesta pasta, no mesmo commit que atualiza a página (rotinas: terça/quinta pós-sessão, quarta/sexta conferência do resumo, Termômetro das redes diário às 8h). Se já existir cópia da data, a nova coleta entra como `AAAA-MM-DD-2`, `-3` etc. — nunca sobrescreve.
- **Cópias antigas nunca são apagadas nem editadas.** Correção de erro entra na cópia seguinte, com a correção declarada; a cópia antiga fica como registro do que foi publicado naquela data.
- **Privacidade:** backup público não contém textos de comentários, autores de comentários nem dados pessoais. Do Termômetro das redes entram só os agregados por vereador e os posts-fonte. Contatos só os oficiais já publicados nas fichas da Câmara e exibidos na página.
- Existe ainda um espelho local fora do GitHub, mantido pela rotina de atualização, para não depender de um único lugar.

## Cópias existentes

- `2026-12-21/` — primeira cópia, no lançamento: 696 proposições, 356 licitações, 44 contratos, 19 aditivos, 17 cartões de vereadores com foto e Termômetro com 15 cartões.
- `2026-12-21-2/` — mesma coleta, com o bloco "Projeto independente" e contribuição via Pix.
- `2026-12-21-3/` — mesma coleta, com a explicação do método do Termômetro das redes na metodologia.
- `2026-12-21-4/` — mesma coleta, com a grade 4+3 dos cartões de "O que a Câmara não publica".
- `2026-12-21-5/` — mesma coleta, com link do Instagram do autor no rodapé, aviso de uso dos dados e marca registrada.
- `2026-12-21-6/` — mesma coleta, com a bandeira de Senhor do Bonfim ao lado do título.
- `2026-12-21-7/` — mesma coleta, com foto do vereador ao lado do autor na lista principal e filtros das popups em carrossel deslizável.
- `2026-12-21-8/` — mesma coleta, com a metodologia "De onde vêm os números" em 12 cartões separados.
- `2026-12-21-9/` — mesma coleta, com os cartões de Netinho do Táxi e Jeorge Catatau em tons de cinza e a situação de cada um informada.
- `2026-12-21-10/` — mesma coleta, sem a linha "O que propôs até agora · N no total" nos cartões de vereador.
- `2026-12-21-11/` — mesma coleta, com os 703 votos de 2024 e a suplência de Anna Bonfim no cartão dela.
- `2026-12-21-fase2-publicada/` — Fase 2 publicada (contratos, fornecedores e transparência), com correção dos contadores da Fase 1: 39 contratos únicos (44 registros, 5 rescisões), R$ 1.851.643,42 assinados, 356 procedimentos, 19 aditivos, 33 fornecedores.
- `2026-12-21-fase2-abertura-humanizada/` — mesma Fase 2, com abertura humanizada e sem a frase central entre aspas, a pedido de Andre.
- `2026-12-21-fase2-ajustes-visuais/` — Fase 2 com gráficos desembolados, cards à esquerda e lei sem perguntas, a partir de prints de Andre.
- `2026-12-21-fase2-fatos-orcamento-email/` — Fase 2 com escrita focada nos fatos, PPA/LDO/LOA da Prefeitura e correção por e-mail.
- `2026-12-21-fase2-neutra/` — página pública como registro factual neutro, sem selos de alerta nem valores preliminares (21/12/2026).
- `2026-12-21-fase2-sem-destaques/` — Fase 2 sem as seções especiais de fornecedor/tema (RMA, combustível, consultorias, veículo), a pedido de Andre; contratos nas fichas gerais e na lista completa (21/12/2026).
- `2026-12-21-fase2-cards-3x2/` — Fase 2 com "Os números gerais" em 3 colunas × 2 linhas e valores numéricos menores nos cards, a pedido de Andre (21/12/2026).
- `2026-12-21-fase2-fornecedores-10/` — Fase 2 com a lista de fornecedores de 10 em 10 e botão "Ver mais 10", a pedido de Andre (21/12/2026).
- `2026-12-21-lista-completa-10/` — "A lista completa" (licitações, contratos e aditivos) de 10 em 10, com botão "Ver mais 10", a pedido de Andre (21/12/2026).
- `2026-12-22-termometro-diario/` — Termômetro diário às 8h, conferência de 22/12/2026 (post novo sem comentários; percentuais da leitura completa de 21/12 por limite do Instagram).
- `2026-12-22-josemario-posse/` — mesma coleta, com a nota de posse de Josemário Rocha (6/10/2026, após Jeorge Catatau perder o mandato) e selo "titular após retotalização" no cartão dele.
- `2026-12-22-o-que-nao-publica/` — seção "O que a Câmara não publica" enfatizada após solicitação pela Lei de Acesso à Informação e conferência do endereço indicado pela Casa (22/12/2026); mesmos números.
- `2026-12-22-correcao-leimunicipal/` — correção urgente após inspeção visual do endereço indicado pela Câmara: atas, diárias, duodécimo, despesas, RGF, Lei 1.894/2026 e salário estimado de R$ 14.502,41 desde jan/2026; limites e lacunas declarados (22/12/2026).
- `2026-12-22-atualizado-apos-cobranca/` — nota informando que os dados foram atualizados em 22/12/2026 após cobrança por e-mail à Câmara (Lei de Acesso à Informação), com resposta completa pendente; mesmos números.
- `2026-12-22-diarias-funcionarios/` — 22/12/2026: seções Diárias (507 registros de 2025–2026) e Funcionários da Câmara (62 servidores, 27 com ato de nomeação localizado).
- `2026-12-22-menu-motivos-legiveis/` — 22/12/2026: menu hambúrguer de navegação e motivos das diárias legíveis (476 resumidos dos documentos oficiais, 31 como "Motivo no documento oficial"); mesmos números.
- `2026-12-22-despesa-pessoal/` — 22/12/2026: seção "Despesa com pessoal" junto aos Funcionários, com RGF por quadrimestre (2026-Q1: R$ 7.063.987,62 = 1,88% da RCL, limite 6%) e lacunas declaradas.
- `2026-12-22-assessores-vereadores/` — 22/12/2026: vínculo assessor parlamentar ↔ vereador nas fichas (22 de 31 com gabinete identificado na fonte oficial: 11 Presidência, 11 gabinete de vereador nomeado; 9 sem gabinete publicado) e contagem de assessores localizados nos cartões dos vereadores.
- `2026-12-22-assessores-ex-vereadores/` — 22/12/2026: assessora de Jeorge Catatau no passado com foto em cinza (ainda consta na lista atual de 62 servidores; exoneração não localizada) e nenhum assessor localizado para Netinho do Táxi.
- `2026-12-22-assessores-ex-vereadores-ressalva/` — 22/12/2026: assessores de ex-vereadores (Jeorge Catatau e Lúcia Cerqueira) no passado, em cinza, mantidos na lista com ressalva "não consta decreto/portaria de exoneração"; contagem separada: 2 ainda na lista.
- `2026-12-22-conferencia-terca-noite/` — conferência de terça à noite (22/12/2026): sem pauta/resumo novo posterior a 10/12/2026, sem anúncio de recesso/extraordinária localizado e totais do portal iguais aos publicados (356 licitações, 44 registros de contrato, 19 aditivos); só o selo de última conferência atualizado.
- `2026-12-23-termometro-diario/` — Termômetro diário às 8h, conferência de 23/12/2026 (posts novos da retrospectiva do @namidiabahianews e comentários novos no post Helson/Babão, lidos e classificados; janela 24/09–23/12/2026).
- `2026-12-23-numeracao-romana-cargos/` — 23/12/2026: numeração romana dos cargos em maiúscula (Assessor Parlamentar II) e selo de última conferência atualizado; inclui Termômetro diário de 23/12 e conferência de terça à noite pendentes de publicação.
- `2026-12-23-paginas-organograma/` — 23/12/2026: site separado em páginas por seção (início, vereadores, termômetro, dinheiro, diárias, funcionários, transparência) e organograma da Câmara com ocupantes da lista oficial de 62 servidores (66 caixinhas, 52 com ocupante localizado); cópia completa das 7 páginas + dados.json.
- `2026-12-23-fabiana-assessora-sarah/` — 23/12/2026: Fabiana Martins Da Silva vinculada à vereadora Sarah do Niltão conforme informação da Câmara, com divergência da lista oficial (gabinete de Lúcia Cerqueira) declarada e ato de nomeação/transferência ainda não localizado; assessores de ex-vereadores ainda na lista: 1 (Daiane). Cópia completa das 7 páginas + dados.json.
- `2026-12-23-posicao-camara-daiane/` — 23/12/2026: posição da Câmara sobre Daiane Freitas Batista registrada com atribuição ao servidor Devid Siqueira (exoneração quando Jeorge Catatau perdeu o mandato e nome ainda na lista pelo pagamento posterior das verbas rescisórias); ato de exoneração ainda não localizado nas publicações oficiais e solicitado à Câmara. Cópia completa das 7 páginas + dados.json.
- `2026-12-23-beatriz-diretora-atendimento/` — 23/12/2026: Beatriz Souza de Carvalho Oliveira incluída como Diretora de Atendimento pela Portaria nº 107/2026 (Diário Oficial do Legislativo nº 1712, 23/11/2026, p. 3), documento apresentado à redação; não constava na lista oficial de 62 servidores conferida em 22/12/2026. Total: 63 servidores identificados. Cópia completa das 7 páginas + dados.json.
- `2026-12-23-assessores-gabinetes-informados/` — 23/12/2026: gabinetes dos 9 assessores parlamentares que estavam sem gabinete publicado informados pela Câmara, com documentação solicitada; 31 de 31 assessores com vínculo identificado. Cópia completa das 7 páginas + dados.json.
- `2026-12-23-vitor-fernandes-assessor-josemario/` — 23/12/2026: Vitor Fernandes incluído como assessor de Josemário Rocha por informação trazida à redação, sem nível I/II confirmado e sem ato localizado; não constava na lista oficial de 62 servidores. Total: 64 servidores identificados e 32 assessores parlamentares identificados. Cópia completa das 7 páginas + dados.json.
- `2026-12-23-tabelas-duodecimo-despesa-cartao/` — 23/12/2026: ajuste visual nas tabelas do Duodécimo e da Despesa com pessoal e no menu do rodapé das 7 páginas (cartões com cantos arredondados, colunas equilibradas, leitura no celular), sem alteração de valores, lacunas, fontes, links ou textos. Cópia completa das 7 páginas + dados.json.
- `2026-12-23-sem-menu-rodape/` — 23/12/2026: removido o menu/bloco de links do rodapé das 7 páginas, a pedido de Andre; mantidos crédito final, projeto independente/Pix, menu de topo e hambúrguer; removida toda menção visível a "Fase 2", seção renomeada para "Para onde vai o dinheiro da Câmara?". Cópia completa das 7 páginas + dados.json.
- `2026-12-24-termometro-diario/` — Termômetro diário às 8h, conferência de 24/12/2026 (janela 25/09–24/12/2026; oito vereadores com percentual; Anna Bonfim e Tavinho com os primeiros comentários classificados, sem percentual). Cópia completa das 8 páginas + dados.json.
- `2026-12-24-termometro-popup-temas/` — 24/12/2026: ajuste visual no popup do Termômetro (temas em cartão arredondado com fundo suave e negrito, percentuais em caixas coloridas, posts-fonte limpos), a pedido de Andre; mesmos números da coleta das 8h. Cópia completa das 8 páginas + dados.json.
- `2026-12-24-termometro-temas-sem-traco/` — 24/12/2026: removido o traço azul lateral dos itens de "Temas que mais apareceram" no popup do Termômetro, a pedido de Andre; só visual, mesmos números da coleta das 8h. Cópia completa das 8 páginas + dados.json.
- `2026-12-24-conferencia-quinta-noite/` — conferência de quinta à noite (24/12/2026): sem pauta/resumo novo posterior a 10/12/2026, sem anúncio de recesso/extraordinária/retorno de dezembro/2026 e totais do portal iguais aos publicados (356 licitações, 44 registros de contrato, 19 aditivos); só o selo de última conferência atualizado.
- `2026-12-25-termometro-diario/` — Termômetro diário às 8h, conferência de 25/12/2026 (janela 26/09–25/12/2026; nenhum post novo de terceiro citando vereador; +4 comentários negativos no post de cobrança sobre o Hospital Estadual Dom Antônio Monteiro para Weslen Aquino, Sarah do Niltão, Rê do Sindicato e Cleiton Vieira). Cópia completa das 8 páginas + dados.json.
- `2026-12-26-termometro-diario/` — Termômetro diário às 8h, conferência de 26/12/2026 (janela 27/09–26/12/2026; nenhum post novo de terceiro citando vereador; +1 comentário negativo no post Helson/Babão para cada citado; posts de 26/09 sobre Weslen Aquino fora da janela e amostra recalculada, n=431). Cópia completa das 8 páginas + dados.json.
- `2026-12-27-termometro-diario/` — Termômetro diário às 8h, conferência de 27/12/2026 (janela 28/09–27/12/2026; nenhum post novo de terceiro citando vereador e nenhum comentário novo classificado; percentuais iguais aos de 26/12; oito vereadores com percentual). Cópia completa das 8 páginas + dados.json.
- `2026-12-28-termometro-diario/` — Termômetro diário às 8h, conferência de 28/12/2026 (janela 29/09–28/12/2026; nenhum post novo de terceiro citando vereador; +2 comentários neutros no post de cobrança sobre o Hospital Estadual Dom Antônio Monteiro para Weslen Aquino, Sarah do Niltão, Rê do Sindicato e Cleiton Vieira; oito vereadores com percentual). Cópia completa das 8 páginas + dados.json.
- `2026-12-29-termometro-diario/` — Termômetro diário às 8h, conferência de 29/12/2026 (janela 30/09–29/12/2026; post novo sobre Cleiton Vieira, ainda sem comentários; reel do @nonatonoticia não abriu; post de 29/09 sobre Weslen Aquino fora da janela e amostra recalculada, n=406, 72% positivo; oito vereadores com percentual). Cópia completa das 8 páginas + dados.json.
