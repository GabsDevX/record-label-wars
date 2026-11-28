<img src="../assets/editorial/direction.svg" alt="Direção do projeto — v0.3" width="100%">

[Início](../README.md) · [Origem](../docs/CONCEPT.md) · [Regulamento](../docs/RULES.md) · [Pesquisa](../docs/RESEARCH.md) · [Direção vigente](../docs/CURRENT_DIRECTION.md) · [Partidas](../experiments/README.md) · [Contribuir](../CONTRIBUTING.md)

# Direção vigente — v0.3 (28/11/2026)

Este documento consolida o que decidi depois dos dois documentos de concepção que antecederam o repositório: *Record Label Wars — Competitive Catalog Engine* (v0.1) e *AD/CCE — Relatório de Implementação e Validação* (v0.2). Os dois continuam valendo como registro da evolução do projeto, mas não como especificação: onde este texto diverge deles, prevalece este texto. Nada aqui descreve um produto validado, e mudanças de escopo passam por mim.

## Identidade e limites

Record Label Wars é um laboratório aberto e recreativo, independente dos meus outros projetos. Não pretendo transformá-lo em uma nova startup nem deixar que ele dispute atenção com meu trabalho principal. Não há plano de monetização em curso, afiliação, parceria, integração comercial autorizada ou calendário de entregas. A licença MIT cobre apenas o código original; não transfere direitos de terceiros e, como qualquer licença MIT, permite que outras pessoas reutilizem o código inclusive para fins comerciais.

O projeto nasceu da curiosidade e do prazer de ouvir, sem nenhuma exigência acadêmica por trás. A competição é um formato opcional. O que me interessa investigar é a autonomia de quem escuta para seguir relações musicais que façam sentido e compartilhar essas descobertas com outras pessoas. A analogia com Football Manager ajudou a pensar escalações e regras, mas não implica construir um jogo completo.

## Nomenclatura — decisão de 28/11/2026

Mantive **Record Label Wars** como nome do repositório, do laboratório e da modalidade competitiva. *Wars* indica rivalidade artística em sentido figurado. **CCE (Competitive Catalog Engine)** é o nome do núcleo técnico em desenvolvimento, e **AD (Associative Discovery)** é o nome da modalidade de descoberta. AD e RLW são experiências distintas e complementares, que no futuro poderão usar o mesmo núcleo. Essa divisão é conceitual e não significa que todos os módulos já existam.

Se o CCE vier a ser publicado como API ou biblioteca autônoma, poderá ganhar identidade própria sem que o laboratório seja renomeado ou sua história reescrita. Essa decisão não altera o regulamento v0.1, os identificadores RLW, as playlists, as matrizes, os resultados ou as licenças, e não estabelece plano comercial.

## AD, CCE e RLW

<img src="../assets/editorial/identity-map.svg" alt="CCE núcleo em desenvolvimento; AD descoberta e RLW experiência competitiva." width="100%">

**AD (Associative Discovery)** é a descoberta e a redescoberta guiadas por relações explícitas entre gravações, artistas ou contextos. No desenho experimental original, a modalidade exige uma âncora familiar ao ouvinte e um destino desconhecido. A redescoberta de repertório esquecido é uma extensão proposta depois e não faz parte do teste original.

**CCE (Competitive Catalog Engine)** é o motor, independente das experiências que o usam, responsável por elegibilidade, associação, seleção, agrupamento e emparelhamento sob restrições. Compatibilidade, para o CCE, nunca significa superioridade artística.

**RLW (Record Label Wars)** é a primeira experiência comunitária e competitiva, organizada por regulamentos versionados, escalações e arbitragem humana. Temporadas e participação social contínua são possibilidades, não funcionalidades disponíveis.

## Decisões posteriores aos documentos de concepção

1. **Público prioritário.** O projeto se dirige primeiro ao entusiasta que explora influências, épocas, artistas e gravadoras. Apoiar o ouvinte iniciante e criar em conjunto com músicos experientes são caminhos possíveis, mas análise acústica especializada não é requisito do MVP.
2. **Conhecimento documentado.** As relações entre gravações são tipadas: influência histórica, vínculo de selo, versão de gravação, associação estética, contexto cultural. Uma associação subjetiva não prova influência. Cada relação registra fontes, trechos autorizados ou paráfrases, divergências e grau de incerteza. A confiança verbal de um modelo de IA não conta como evidência.
3. **Identidade das gravações.** Obra, fonograma, lançamento e edição digital são entidades distintas. ISRC, ISWC, número de catálogo, UPC/EAN e identificadores externos se referem a entidades diferentes, e nenhum deles comprova sozinho titularidade ou identidade acústica. Metadados coincidentes em várias bases não significam que essas bases sejam fontes independentes.
4. **Serviços de streaming.** Spotify e os demais serviços são destinos externos de reprodução, não autoridade histórica. O protótipo usa hyperlinks públicos e dispensa API, player incorporado, áudio hospedado, extração acústica, scraping e treinamento com conteúdo de streaming. Qualquer integração futura depende de revisão e da autorização aplicável. Um link público não equivale a licença para uso comercial nem para coleta de dados.
5. **Comunidade.** Comunidade, aqui, quer dizer participação em torno do repertório: batalhas, critérios, comentários e contribuições registrados, com respeito à privacidade de quem participa. Audiência medida em números não é o objetivo. Cada ouvinte pode usar o serviço de reprodução que preferir. Uma interface comunitária própria fica para depois; por ora, o ambiente é o GitHub.
6. **Termo de comparação.** O CCE deve ser comparado com um assistente generalista bem instruído e conectado a um catálogo, e não somente com uma playlist convencional. O Spotify já recomenda músicas, e o projeto não reivindica novidade ou superioridade sem essa comparação. A diferença que pretendo demonstrar está na verificabilidade, nas regras persistentes e na agência curatorial de quem monta a partida.
7. **Escopo imediato.** O esforço atual se limita a registrar os experimentos existentes e a construir uma pequena prova de conceito de procedência, elegibilidade e emparelhamento. API própria, grafo de conhecimento extenso, frontend, recursos sociais, MIR e embeddings ficam para depois, condicionados a utilidade demonstrada, recursos disponíveis e direitos adequados.

## Estado atual

O regulamento experimental continua na v0.1. A consolidação v0.3 muda a direção da pesquisa, não as regras das partidas já registradas.

Estão implementados os registros das duas partidas, a matriz curatorial de 121 valores, a atribuição exata para matrizes pequenas e os testes automatizados. A playlist intercalada da RLW-002 foi verificada durante a experiência inicial (documento v0.1, p. 7); ela segue uma intercalação sequencial e não resulta da otimização nem de qualquer análise acústica. Continuam pendentes a auditoria histórica, a recuperação dos descritores originais, a verificação das matrizes sonoras (o vínculo entre cada edição digital e a gravação original) e os testes com ouvintes.

## Próxima entrega mínima

As 22 gravações da RLW-002 serão o conjunto piloto, usado para documentação e teste, sem servir de corpus de treinamento. O objetivo é documentar um conjunto pequeno de relações e decisões de elegibilidade, com fontes e estado de cada uma; reproduzir os resultados matemáticos; e manter a possibilidade de pares não atribuídos. Nenhuma relação ou gravação será homologada sem evidência suficiente, e nenhuma dependência, coleta automática ou produto novo entra no projeto sem necessidade demonstrada.

Ver também [pesquisa e validação](RESEARCH.md), [regulamento](RULES.md) e [registro das partidas](../experiments/README.md).
