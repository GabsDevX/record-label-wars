<img src="../assets/editorial/research.svg" alt="Da escuta à evidência — registro de pesquisa" width="100%">

[Início](../README.md) · [Origem](../docs/CONCEPT.md) · [Regulamento](../docs/RULES.md) · [Pesquisa](../docs/RESEARCH.md) · [Direção vigente](../docs/CURRENT_DIRECTION.md) · [Partidas](../experiments/README.md) · [Contribuir](../CONTRIBUTING.md)

# Registro de pesquisa

## Evidência e limites

<img src="../assets/editorial/experiment.svg" alt="Atribuição sequencial 548, ótimo 612, limiar 50: 527 pontos em 7 pares." width="100%">

Os documentos de concepção de 28/11/2026 (Record Label Wars — Competitive Catalog Engine v0.1, pp. 6–16; AD/CCE — Relatório de Implementação e Validação v0.2, pp. 1–3) descrevem duas seleções de 11 faixas, uma playlist intercalada verificada na ocasião e uma matriz curatorial de 121 valores. PDFs e imagens pessoais não são incluídos nesta distribuição pública inicial.

- Sequencial: 548/11 = 49,82.
- Ótimo completo: 612/11 = 55,64.
- Quatro dos onze pares completos abaixo do limiar exploratório de 50. Há dois ótimos empatados com 612 pontos, ambos com quatro pares abaixo de 50; os pares retornados podem diferir dos publicados.
- Com limiar 50 e pares opcionais: 7 pares, 527 pontos, 4 linhas sem par. Não comparar diretamente médias com denominadores diferentes.
- A origem relatada dos índices (CCE v0.1, p. 12) é Jaccard entre descritores manuais, com pesos efetivos de 37,5% gênero, 25% perfil vocal, 37,5% identidade/estrutura. Não há descritores brutos para reproduzir os índices; não afirmar que foram medidos acusticamente.
- As médias originalmente relatadas no diálogo (49,75 e 55,70) divergem ligeiramente do recálculo dos 121 inteiros (49,82 e 55,64). A causa permanece desconhecida; a matriz inteira é o insumo reproduzível.
- Descritores brutos indisponíveis; nenhuma análise acústica ou aprendizagem de ranking executada.
- Elegibilidade histórica e identidade das versões digitais pendentes de auditoria.

## Questões abertas

1. Registrar relações históricas com fonte, data de consulta, evidência e estado (pendente, sustentada, conflitante, rejeitada).
2. Comparar curadoria documentada com assistente conversacional bem instruído, sob tarefas e recursos equivalentes: precisão, violações, consistência, correções e utilidade.
3. Comparar escuta convencional, pares com relações explícitas e mesmos pares com narrativa competitiva. Isolar cada intervenção. Definir familiaridade, métricas, efeito mínimo, equivalência, randomização e perdas antes de estudo confirmatório.
4. Investigar licenças e termos de cada fonte. Disponibilidade pública não implica licença de reutilização.

Piloto exploratório pequeno não é confirmação de eficácia. Não coletar dados pessoais sem informação e consentimento adequados. Ausência de diferença significativa não prova equivalência.

A programação dinâmica exata serve a matrizes pequenas. Análise acústica exige áudio autorizado. A hipótese central é melhorar a experiência de descoberta, não apenas o escore matemático.

## Protocolo histórico AD/CCE v0.2 (p. 3)

<img src="../assets/editorial/validation-design.svg" alt="Protocolo A/B/C proposto: ordem convencional, pares explícitos e mesmos pares com competição." width="100%">

A: mesmas faixas em ordem convencional, sem pares explícitos. B: pares compatíveis com vínculo explícito e familiaridade aferida previamente. C: mesmos pares, ordem e interface de B, com equipes e votação. B−A mede o pacote comparativo; C−B mede o pacote competitivo, não componentes isolados. H1: B supera A em descobertas salvas; H2: B supera A em conclusão; H3: C supera B em conclusão.

Métrica primária proposta: conclusão da sessão (cada faixa com pelo menos 90% de reprodução). Secundárias: descobertas salvas, intenção de repetir, abandono e adequação percebida. Parâmetros de planejamento, não resultados: efeito mínimo 10 p.p., margem de equivalência ±5 p.p., alfa 0,05, poder 80%; aproximação de 388 por braço para 50% versus 60%, antes de ajustes e perdas. TOST requer dimensionamento próprio. Piloto original sugerido: 30–60 participantes, exploratório. Uma sugestão posterior de 60–100 participantes foi apresentada em uma avaliação de produto compartilhada pelo mantenedor na conversa de 28/11/2026; não é uma estimativa amostral validada nem mudança homologada.

Para equivalência prática, IC de 90% inteiramente na margem predefinida (TOST). Inconclusão não prova ausência de efeito. Para demonstrar efeito verdadeiro de pelo menos 10 p.p., exigir limite inferior do IC superior ao limiar; não confundir isso com estimativa pontual ≥10 p.p. e superioridade significativa. Pré-registrar hipóteses, multiplicidade, métricas, familiaridade, perdas, subgrupos e coleta autorizada.

## Validação vigente — dois estudos distintos, ainda propostos

**Estudo de engenharia prioritário:** comparar a curadoria CCE com um assistente generalista (ex.: ChatGPT com Spotify) nas mesmas tarefas, critérios, acesso lícito às fontes e condições de tempo. Métricas: afirmações sustentadas, precisão contra referência auditada, violações de elegibilidade, consistência intersessão, correções humanas, tempo e utilidade. Usar avaliação independente e não confundir disponibilidade do streaming com acurácia histórica. Testar primeiro o conjunto pequeno de RLW-002.

**Estudo de experiência posterior:** preservar o desenho A/B/C histórico acima. Uma proposta ampliada de quatro braços foi discutida (Spotify convencional, ChatGPT+Spotify, CCE, CCE+competição); suas letras não são as do desenho original. O contraste CCE versus assistente testa valor adicional do sistema; CCE versus CCE+competição testa o pacote lúdico. Antes de executar, definir braços e intervenções de forma explícita e comparável. Nenhum desenho foi executado ou pré-registrado.

## Referências e restrições

- [Spotify Developer Policy](https://developer.spotify.com/policy), referência do CCE v0.1: o documento de 28/11/2026 registrou restrições a jogos e uso de conteúdo da plataforma em IA por desenvolvedores. Verificar condições vigentes antes de qualquer integração; não extrapolar permissões do plugin oficial para uma aplicação independente.
- [MusicBrainz](https://musicbrainz.org/): fonte candidata; revisar licença por conjunto de dados e termos da API.
- [IFPI ISRC](https://isrc.ifpi.org/): referência de identidade de gravações, não prova de titularidade ou identidade acústica.
- [SciPy linear_sum_assignment](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html): método de atribuição usado no recálculo do PDF; o protótipo Python usa programação dinâmica exata.

Não se utiliza áudio ou API de streaming neste protótipo; links externos não eliminam obrigações autorais ou contratuais aplicáveis.
