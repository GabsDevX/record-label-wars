<img src="../assets/editorial/research.svg" alt="Registro de pesquisa" width="100%">

[Início](../README.md) · [Origem](../docs/CONCEPT.md) · [Regulamento](../docs/RULES.md) · [Pesquisa](../docs/RESEARCH.md) · [Direção vigente](../docs/CURRENT_DIRECTION.md) · [Partidas](../experiments/README.md) · [Contribuir](../CONTRIBUTING.md)

# Registro de pesquisa

## Base documental

Os resultados abaixo partem de dois documentos de concepção datados de 28/11/2026: *Record Label Wars — Competitive Catalog Engine* v0.1 (pp. 6–16) e *AD/CCE — Relatório de Implementação e Validação* v0.2 (pp. 1–3). Eles descrevem as duas seleções de 11 faixas da RLW-002, a playlist intercalada verificada naquela ocasião e a matriz curatorial de 121 valores. Os PDFs e as imagens pessoais que os acompanham não fazem parte desta distribuição pública; a matriz está reproduzida integralmente em [`experiments/rlw-002-matrix.json`](../experiments/rlw-002-matrix.json).

## Resultados reproduzidos

<img src="../assets/editorial/experiment.svg" alt="Atribuição sequencial 548, ótimo 612, limiar 50: 527 pontos em 7 pares." width="100%">

| Distribuição | Pontos | Pares | Média por par | Linhas sem par |
|---|---:|---:|---:|---:|
| Sequencial (Brasil[i] × EUA[i]) | 548 | 11 | 49,82 | 0 |
| Ótimo completo | 612 | 11 | 55,64 | 0 |
| Limiar 50, pares opcionais | 527 | 7 | 75,29 | 4 |

Na atribuição ótima completa, quatro dos onze pares ficam abaixo do limiar exploratório de 50. Existem dois ótimos empatados em 612 pontos, ambos com quatro pares abaixo de 50, de modo que os pares devolvidos por `src/matching.py` podem diferir dos publicados no documento v0.1 (p. 13) sem que o total mude. Os testes automatizados verificam as duas atribuições.

Com limiar 50 e pares opcionais, a média sobe porque o denominador cai de 11 para 7. As médias da tabela, portanto, não são comparáveis entre si; o total de pontos e o número de pares precisam ser lidos em conjunto.

## Procedência dos escores

Segundo o documento v0.1 (p. 12), os índices foram obtidos por similaridade de Jaccard entre descritores atribuídos manualmente, com pesos efetivos de 37,5% para gênero, 25% para perfil vocal e 37,5% para identidade e estrutura. Os descritores brutos não foram preservados, por isso a geração dos índices não pode ser reproduzida, e nenhum deles resulta de medição acústica.

As médias relatadas no diálogo que originou a matriz (49,75 e 55,70) diferem ligeiramente das obtidas pelo recálculo com os 121 inteiros publicados (49,82 e 55,64). A causa da diferença é desconhecida. A matriz de inteiros é o insumo reproduzível e a referência para qualquer comparação.

## Limitações

Nenhuma análise acústica ou aprendizagem de ranking foi executada. A elegibilidade histórica de cada gravação e a correspondência entre as versões digitais e os lançamentos originais continuam pendentes de auditoria.

A programação dinâmica exata usada no protótipo é adequada a matrizes pequenas, como a de 11 × 11, e foi limitada a 16 linhas e 16 colunas. Uma análise acústica exigiria acesso a áudio autorizado. A hipótese central do laboratório diz respeito à experiência de descoberta; um escore matemático mais alto, isoladamente, não a confirma.

## Questões abertas

1. **Relações históricas.** Registrar cada relação com fonte, data de consulta, evidência e estado: pendente, sustentada, conflitante ou rejeitada.
2. **Curadoria documentada e assistente conversacional.** Comparar os dois com tarefas e recursos equivalentes, medindo precisão, violações de regra, consistência, correções necessárias e utilidade percebida.
3. **Formato de escuta.** Comparar escuta convencional, pares com relações explícitas e os mesmos pares com narrativa competitiva, isolando cada intervenção. Antes de qualquer estudo confirmatório, é preciso definir familiaridade, métricas, efeito mínimo relevante, margem de equivalência, randomização e tratamento de perdas.
4. **Licenças e termos.** Levantar as condições de uso de cada fonte. Uma fonte publicamente acessível não está, por isso, licenciada para reutilização.

Um piloto exploratório pequeno não confirma eficácia, e a ausência de diferença estatisticamente significativa não demonstra equivalência. Nenhum dado pessoal será coletado sem informação clara e consentimento adequado.

## Protocolo histórico AD/CCE v0.2 (p. 3)

<img src="../assets/editorial/validation-design.svg" alt="Protocolo A/B/C proposto: ordem convencional, pares explícitos e mesmos pares com competição." width="100%">

O documento v0.2 propôs três braços experimentais. No braço **A**, as mesmas faixas são ouvidas em ordem convencional, sem pares explícitos. No braço **B**, as faixas são apresentadas em pares compatíveis, com o vínculo entre elas explicitado e a familiaridade do ouvinte aferida previamente. O braço **C** usa os mesmos pares, a mesma ordem e a mesma interface de B, acrescidos de equipes e votação. O contraste B − A mede o efeito do pacote comparativo, e C − B o do pacote competitivo; nenhum dos dois isola componentes individuais. As hipóteses eram: H1, B supera A em descobertas salvas; H2, B supera A em conclusão da sessão; H3, C supera B em conclusão da sessão.

A métrica primária proposta é a conclusão da sessão, definida como reprodução de pelo menos 90% de cada faixa. As secundárias são descobertas salvas, intenção de repetir, abandono e adequação percebida dos pares. Os parâmetros de planejamento, que não são resultados, eram: efeito mínimo relevante de 10 pontos percentuais, margem de equivalência de ±5 p.p., alfa de 0,05 e poder de 80%. Para proporções de 50% contra 60%, a aproximação normal indica 388 participantes por braço, antes de ajustes para perdas e múltiplos contrastes. O teste de equivalência (TOST) exige dimensionamento próprio. O piloto sugerido no documento original tinha de 30 a 60 participantes, com caráter exploratório. Uma sugestão posterior de 60 a 100 participantes apareceu em uma avaliação de produto que compartilhei na conversa de 28/11/2026; não é uma estimativa amostral validada nem uma mudança adotada.

A equivalência prática exige que o intervalo de confiança de 90% fique inteiramente dentro da margem predefinida (TOST). Um resultado inconclusivo não prova ausência de efeito. Para demonstrar um efeito verdadeiro de pelo menos 10 p.p., o limite inferior do intervalo de confiança precisa superar esse valor; uma estimativa pontual acima de 10 p.p. acompanhada de superioridade significativa não é a mesma coisa. Hipóteses, correção para multiplicidade, métricas, critério de familiaridade, tratamento de perdas, subgrupos e forma de coleta autorizada devem ser pré-registrados.

## Validação proposta na direção v0.3

A [direção vigente](CURRENT_DIRECTION.md) separa a validação em dois estudos distintos. Nenhum deles foi executado ou pré-registrado.

O **estudo de engenharia**, prioritário, compara a curadoria feita com o CCE a um assistente generalista (por exemplo, ChatGPT com acesso ao Spotify), sob as mesmas tarefas, os mesmos critérios, o mesmo acesso lícito às fontes e as mesmas condições de tempo. As métricas são afirmações sustentadas por fonte, precisão contra uma referência auditada, violações de elegibilidade, consistência entre sessões, correções humanas necessárias, tempo e utilidade. A avaliação deve ser independente, e a disponibilidade de uma faixa no streaming não pode ser tomada como prova de acurácia histórica. O primeiro teste usa o conjunto pequeno da RLW-002.

O **estudo de experiência**, posterior, preserva o desenho A/B/C histórico descrito acima. Também foi discutida uma versão ampliada, com quatro braços: Spotify convencional, ChatGPT com Spotify, CCE, e CCE com competição. As letras desses braços não correspondem às do desenho original. Nessa versão, o contraste entre CCE e assistente mede o valor adicional do sistema, e o contraste entre CCE e CCE com competição mede o pacote lúdico. Antes da execução, braços e intervenções precisam ser definidos de forma explícita e comparável.

## Referências e restrições

- [Spotify Developer Policy](https://developer.spotify.com/policy), citada no documento v0.1. O documento de 28/11/2026 registrou restrições a jogos e ao uso de conteúdo da plataforma em modelos de IA por desenvolvedores externos. As condições vigentes devem ser verificadas antes de qualquer integração, e as permissões do plugin oficial em assistentes conversacionais não se estendem a uma aplicação independente.
- [MusicBrainz](https://musicbrainz.org/): fonte candidata; a licença de cada conjunto de dados e os termos da API ainda precisam ser revisados.
- [IFPI ISRC](https://isrc.ifpi.org/): referência para a identificação de gravações; não prova titularidade nem identidade acústica.
- [SciPy `linear_sum_assignment`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html): método usado no recálculo apresentado no documento v0.1. O protótipo em Python resolve o mesmo problema por programação dinâmica exata.

O protótipo não usa áudio nem API de streaming. Links externos não dispensam as obrigações autorais e contratuais aplicáveis.
