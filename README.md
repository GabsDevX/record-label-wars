# Record Label Wars

**An open lab for musical discovery, comparative listening and playful historical curation.**

Um laboratório independente de experimentação musical. Nasceu de uma conversa sobre aviação que levou a Elvis Presley, Roy Hamilton, Evaldo Braga e a um campeonato imaginário entre gravadoras. A ideia é explorar catálogos, montar seleções, ouvir, discutir e registrar descobertas — sem transformar o hobby em obrigação.

## O que fazemos

- **Record Label Wars (RLW):** competições curatoriais entre gravadoras, países ou épocas.
- **Associative Discovery (AD):** descoberta musical por relações explícitas entre gravações, com familiaridade avaliada pelo ouvinte.
- **Competitive Catalog Engine (CCE):** experimentos de elegibilidade, associação e otimização de pares. Não é um sistema acústico implementado.

## Primeiras partidas

| Registro | Recorte | Seleções | Resultado |
|---|---|---|---|
| RLW-001 | 1954–1959 | [Sun](https://open.spotify.com/playlist/1I91FvwNp7GT2vRvBDQJe7) × [Chess](https://open.spotify.com/playlist/7skDXFwPbz3AzZkC1pFrvO) | 4,8 × 4,5 (avaliação individual) |
| RLW-002 | 1971–1973 | [Philips/Polydor — Brasil](https://open.spotify.com/playlist/60jvqMWapfyrHSNcI1fffV) × [Columbia/Epic — EUA](https://open.spotify.com/playlist/1ukdrPz3411V4DVRdXadHa) | Sem resultado final registrado |

Os links encaminham ao serviço externo. Não hospedamos áudio, não extraímos conteúdo e não dependemos de API de streaming. A elegibilidade histórica ainda requer auditoria por fonograma.

## Reproduzir o primeiro experimento

Python 3.10+; sem dependências externas. Na raiz:

```sh
python src/matching.py
python src/matching.py --threshold 50
python src/matching.py --matrix outra-matriz.json
python -m unittest discover -s tests -v
```

A matriz experimental de 121 escores reproduz 612 pontos contra 548 na ordem sequencial. Os escores são ilustrativos, não acústicos; os descritores brutos não estão disponíveis. A otimização é reproduzível, mas a produção dos escores não é.

## Documentação

- [Direção vigente v0.3 — leia primeiro](docs/CURRENT_DIRECTION.md)
- [Orientação de colaboração para agentes](AGENTS.md)

- [Origem e princípios](docs/CONCEPT.md)
- [Regulamento experimental](docs/RULES.md)
- [Evidência, limites e validação](docs/RESEARCH.md)
- [Contribuições](CONTRIBUTING.md)
- [Registro das primeiras partidas](experiments/README.md)
- [Matriz de compatibilidade](experiments/rlw-002-matrix.json)

## Estado e licença

Protótipo recreativo e de pesquisa, sem parceria ou endosso de plataformas, monetização planejada ou promessa de desenvolvimento contínuo. Código original sob a licença MIT existente. Direitos de terceiros não são concedidos por essa licença. Não é aplicação implantada nem serviço de streaming.

A diversão vem primeiro. Contribua com ideias, evidências e experiências de escuta.
