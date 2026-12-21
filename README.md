# Radar Bonfim

O que os vereadores de Senhor do Bonfim-BA pedem pelo seu bairro, rua ou povoado — só com dados oficiais.

Inspirado no [Radar PTlândia](https://radarptlandia.org/) (Hortolândia-SP) e no manual "Como criar o Radar da sua cidade", de Gabriel Damasceno.

## Fontes oficiais

- **Câmara Municipal de Senhor do Bonfim** — pautas (Expediente e Ordem do Dia) e resumos das sessões: https://www.camarasenhordobonfim.ba.gov.br/
- **Processos Legislativos da Câmara**: https://www.camarasenhordobonfim.ba.gov.br/processos-legislativos/
- **SAI / transparência da Câmara** (licitações, contratos, Diário Oficial, SIC): https://sai.io.org.br/ba/camarasenhordobonfim/Site

Cada proposição exibida linka a publicação oficial de onde foi coletada.

## Cobertura desta versão

- 336 proposições de 52 pautas/resumos oficiais, de 26/02/2026 a 10/12/2026, coletadas em 21/12/2026.
- Classificação automática em pedidos de melhoria, homenagens, propostas de lei, cobranças e outros — com margem de erro declarada na página.

## Lacunas declaradas (não inventamos dado)

- **Pauta não é aprovação nem presença.** Expediente/Ordem do Dia é a pauta prévia da sessão.
- A Câmara não publica, nas fontes conferidas em 21/12/2026, lista de presença nem boletim de votação nominal preenchidos (módulos do portal de transparência vazios). "Aprovado por unanimidade dos presentes" não é placar.
- A lista de vereadores do site oficial está desatualizada; por isso a página não exibe partido/foto até haver lista oficial atual confiável.
- Mesma régua para todos os vereadores, de todos os partidos. Sem nota, sem opinião: só o dado oficial, com link para a fonte.

## Como atualizar

- `index.html` é a página publicada pelo GitHub Pages (workflow em `.github/workflows/pages.yml`).
- `.github/workflows/monitor.yml` roda todo dia e verifica se a Câmara publicou pauta/resumo novo; se houver novidade, abre um aviso (issue) neste repositório para a coleta ser revisada e incorporada. Coleta incompleta ou estranha não republica o site: fica a última versão boa.

## Achou um erro?

Abra uma issue neste repositório ou peça o dado à Câmara pelo SIC (Lei de Acesso à Informação) no portal SAI. Se a Câmara corrigir o registro oficial, o número daqui muda na atualização seguinte.

Projeto do Portal do Piemonte / Rede PNI de Comunicação.
