<img src="../assets/editorial/direction.svg" alt="O norte do laboratório — direção vigente v0.3" width="100%">

[Início](../README.md) · [Origem](../docs/CONCEPT.md) · [Regulamento](../docs/RULES.md) · [Pesquisa](../docs/RESEARCH.md) · [Direção vigente](../docs/CURRENT_DIRECTION.md) · [Partidas](../experiments/README.md) · [Contribuir](../CONTRIBUTING.md)

# Direção vigente — v0.3 (28/11/2026)

Registro de consolidação da concepção posterior aos PDFs CCE v0.1 e AD/CCE v0.2. Não é alegação de produto validado. Este documento organiza decisões discutidas com o mantenedor; alterações de escopo dependem de sua aprovação. Os PDFs continuam sendo registros históricos, não requisitos imutáveis.

## Identidade e limites

Record Label Wars é um laboratório aberto e recreativo, independente de outros projetos do mantenedor. O mantenedor não pretende assumir outra startup ou comprometer seu foco principal. Não há plano de monetização vigente, afiliação, parceria, integração comercial autorizada ou obrigação de calendário. A licença MIT do código não transfere direitos de terceiros e permite reutilização comercial por terceiros.

A experiência nasce da curiosidade, da escuta e da participação, não de uma exigência acadêmica. A competição é opcional. O valor a investigar é a autonomia para explorar relações musicais significativas e compartilhar experiências em comunidade. A analogia com Football Manager não obriga a construir um jogo completo.

## Identidade e nomenclatura — decisão de 28/11/2026

O mantenedor aprovou a preservação de **Record Label Wars** como nome do repositório, do laboratório e da modalidade competitiva. O termo *Wars* expressa rivalidade artística em sentido figurado. **CCE (Competitive Catalog Engine)** designa o núcleo tecnológico em desenvolvimento; **AD (Associative Discovery)** designa a modalidade de descoberta musical. AD e RLW são experiências distintas e complementares, que podem futuramente recorrer ao mesmo núcleo. Essa organização é conceitual e não implica que todos os módulos já estejam implementados.

Se uma API ou biblioteca autônoma do CCE vier a ser desenvolvida, poderá assumir identidade própria sem renomear o laboratório nem reescrever sua história. A decisão não altera o regulamento v0.1, os IDs RLW, playlists, matrizes, resultados ou licenças, nem estabelece um plano comercial.

## Três conceitos, sem confundir funções

<img src="../assets/editorial/identity-map.svg" alt="CCE núcleo em desenvolvimento; AD descoberta e RLW experiência competitiva." width="100%">

- AD (Associative Discovery): descoberta e redescoberta orientadas por relações explícitas entre músicas, artistas ou contextos. A modalidade experimental original exige âncora familiar e destino desconhecido; redescoberta de repertório esquecido é uma extensão proposta, não parte do teste original.
- CCE (Competitive Catalog Engine): motor independente para elegibilidade, associação, seleção, agrupamento e emparelhamento sob restrições. Compatibilidade não significa superioridade artística.
- RLW (Record Label Wars): primeira experiência comunitária e competitiva, com regulamentos versionados, seleções e arbitragem humana. Temporadas e participação social persistente são possibilidades, não funcionalidades entregues.

## Decisões posteriores aos PDFs

1. Priorizar o entusiasta que explora influências, épocas, artistas e gravadoras. A assistência ao ouvinte iniciante e a cocriação com músicos experientes são vertentes possíveis, mas análise acústica especializada não é requisito do MVP.
2. Construir conhecimento documentado com relações tipadas: influência histórica, vínculo de selo, versão de gravação, associação estética, contexto cultural. Uma associação subjetiva não constitui prova de influência. Registrar fontes, trechos autorizados ou paráfrases, divergências e incerteza. Não usar confiança verbal da IA como evidência.
3. Separar obra, fonograma, lançamento e edição digital. ISRC, ISWC, catálogo, UPC/EAN e identificadores externos identificam entidades diferentes; nenhum comprova sozinho titularidade ou autenticidade acústica. Convergência de metadados não implica fontes independentes.
4. Tratar Spotify e demais serviços como destinos externos de reprodução, não como autoridade histórica exclusiva. O protótipo usa hyperlinks públicos e não requer API, player incorporado, áudio hospedado, extração acústica, scraping ou treinamento com conteúdo de streaming. Uma integração futura requer revisão e autorização aplicável. Links não equivalem automaticamente a licença para todas as atividades comerciais ou para coleta de dados.
5. Comunidade significa participação em torno do repertório, não apenas audiência estatística. Registrar batalhas, critérios, comentários e contribuições; respeitar privacidade. Ouvintes podem escolher diferentes serviços de reprodução. A interface comunitária é futura; GitHub é o ambiente inicial.
6. Comparar o CCE com um assistente generalista bem instruído e conectado a catálogo, não somente com uma playlist convencional. O Spotify já recomenda músicas; não alegar novidade ou superioridade sem comparação. A diferenciação proposta é verificabilidade, regras persistentes e agência curatorial.
7. Limitar o esforço imediato ao registro dos experimentos existentes e a uma pequena prova de conceito de proveniência, elegibilidade e emparelhamento. API própria, grafo amplo, frontend, social, MIR e embeddings são possibilidades posteriores, condicionadas a utilidade, recursos e direitos.

## Estado atual

O regulamento experimental permanece na v0.1; a consolidação v0.3 altera a direção de pesquisa, não as regras das partidas já registradas.

Implementado: registros de duas batalhas, matriz curatorial de 121 valores, atribuição exata de pequena escala e testes. A playlist intercalada foi verificada na experiência inicial (documento v0.1, p. 7), é uma intercalação sequencial, não resulta da otimização nem de análise acústica. A auditoria histórica, os descritores originais, a verificação de matrizes sonoras e os ensaios com usuários permanecem pendentes.

## Próxima entrega mínima

Usar as 22 gravações de RLW-002 como conjunto piloto, não como corpus de treinamento. Documentar um pequeno conjunto de relações e decisões de elegibilidade, com fontes e estado; reproduzir os resultados matemáticos; permitir pares não atribuídos. Não homologar relações ou gravações sem evidência suficiente. Não introduzir dependências, coleta automática ou novos produtos sem necessidade demonstrada.

Ver também [pesquisa e validação](RESEARCH.md), [regulamento](RULES.md) e [registro de experimentos](../experiments/README.md).
