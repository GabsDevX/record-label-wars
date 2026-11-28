<div align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/rlw-hero-mobile.svg" />
    <img src="assets/rlw-hero.svg" alt="Record Label Wars — laboratório aberto de descoberta musical. Escute, compare, descubra." width="100%" />
  </picture>
  <p><a href="#experiencias"><b>Experiências</b></a> · <a href="#participar"><b>Participar</b></a> · <a href="#motor"><b>Motor CCE</b></a> · <a href="#evidencia"><b>Evidência</b></a> · <a href="#documentacao"><b>Documentação</b></a></p>
  <p><b>Open source · Python 3.10+ · MIT · Pesquisa experimental</b></p>
</div>

Um laboratório independente de descoberta musical, escuta comparativa e curadoria histórica. Nasceu de uma conversa sobre aviação que levou a Elvis Presley, Roy Hamilton, Evaldo Braga e a um campeonato imaginário entre gravadoras.

> Uma pessoa pode conceber uma experiência. Outra pode vivenciá-la, interpretá-la e criar a sua própria descoberta.

Não é necessário programar, conhecer teoria musical ou criar uma batalha para participar.

## Experiências

### RLW-001 · Sun × Chess (1954–1959)

Duas seleções de 11 artistas. A escuta original foi encerrada com notas individuais de 4,8 e 4,5; elas não representam votação coletiva.

<table>
  <tr>
    <td width="50%"><a href="https://open.spotify.com/playlist/1I91FvwNp7GT2vRvBDQJe7"><img src="assets/sun.svg" alt="Sun Records — 11 faixas, nota individual 4,8/5" width="100%" /></a><br /><a href="https://open.spotify.com/playlist/1I91FvwNp7GT2vRvBDQJe7">Ouvir Sun Records</a></td>
    <td width="50%"><a href="https://open.spotify.com/playlist/7skDXFwPbz3AzZkC1pFrvO"><img src="assets/chess.svg" alt="Chess Records — 11 faixas, nota individual 4,5/5" width="100%" /></a><br /><a href="https://open.spotify.com/playlist/7skDXFwPbz3AzZkC1pFrvO">Ouvir Chess Records</a></td>
  </tr>
</table>

### RLW-002 · Brasil × Estados Unidos (1971–1973)

Philips/Polydor × Columbia/Epic. Duas seleções de 11 faixas, com resultado final ainda não registrado e elegibilidade histórica pendente de auditoria.

<table>
  <tr>
    <td width="50%"><a href="https://open.spotify.com/playlist/60jvqMWapfyrHSNcI1fffV"><img src="assets/brasil.svg" alt="Brasil — Philips/Polydor, 11 faixas" width="100%" /></a><br /><a href="https://open.spotify.com/playlist/60jvqMWapfyrHSNcI1fffV">Ouvir Brasil</a></td>
    <td width="50%"><a href="https://open.spotify.com/playlist/1ukdrPz3411V4DVRdXadHa"><img src="assets/eua.svg" alt="Estados Unidos — Columbia/Epic, 11 faixas" width="100%" /></a><br /><a href="https://open.spotify.com/playlist/1ukdrPz3411V4DVRdXadHa">Ouvir Estados Unidos</a></td>
  </tr>
</table>

<a href="https://open.spotify.com/playlist/6mijWmPLUiOatLceRoyw2V"><img src="assets/interleaved.svg" alt="Brasil × EUA — playlist intercalada original, 22 faixas, cerca de 84 minutos" width="100%" /></a>

[Ouvir a sequência intercalada](https://open.spotify.com/playlist/6mijWmPLUiOatLceRoyw2V) · [Consultar escalações e histórico](experiments/README.md)

A sequência intercalada foi conferida na experiência original; não resulta do algoritmo de otimização. Os links direcionam ao Spotify, serviço externo de reprodução. Disponibilidade e visibilidade para terceiros podem variar.

## Participar

<img src="assets/participate.svg" alt="Três formas de participar: ouvir, interpretar e cocriar" width="100%" />

- **Ouvir:** escolha uma seleção, dê o play e faça sua própria avaliação.
- **Interpretar:** conte o que descobriu, quais relações percebeu ou o que mudaria.
- **Cocriar:** proponha uma nova batalha, um recorte histórico ou um método de curadoria.

[Propor uma experiência ou registrar uma impressão](https://github.com/GabsDevX/record-label-wars/issues/new) · [Como contribuir](CONTRIBUTING.md)

O repositório é o ambiente comunitário inicial. Não há cadastro, votação persistente ou plataforma social própria implementada.

## Motor

<img src="assets/engine.svg" alt="AD: descoberta associativa. RLW: escuta comparativa. CCE: motor de curadoria." width="100%" />

**AD — Associative Discovery:** descoberta por relações explícitas entre gravações, com familiaridade avaliada pelo ouvinte.

**RLW — Record Label Wars:** experiências curatoriais entre gravadoras, países ou épocas. A competição é opcional.

**CCE — Competitive Catalog Engine:** pesquisa de elegibilidade, associação, agrupamento e otimização de pares. O protótipo atual resolve a atribuição a partir de escores fornecidos; não analisa áudio nem seleciona automaticamente um catálogo.

[Direção vigente](docs/CURRENT_DIRECTION.md) · [Regulamento](docs/RULES.md) · [Código](src/matching.py)

## Evidência

<a href="docs/RESEARCH.md"><img src="assets/evidence.svg" alt="RLW-002: 121 escores ilustrativos, 548 pontos sequenciais, 612 no ótimo completo; com limiar 50, 7 pares e 527 pontos." width="100%" /></a>

| Experimento RLW-002 | Resultado reproduzido |
|---|---:|
| Atribuição sequencial | 548 / 1.100 |
| Ótimo completo | 612 / 1.100 |
| Limiar 50, pares opcionais | 527 pontos · 7 pares |
| Escores de entrada | 121 valores curatoriais |

O cálculo de atribuição é reproduzível; a geração dos escores não é, pois os descritores brutos não estão disponíveis. Não há análise acústica, modelo treinado, homologação discográfica ou validação com usuários.

### Reproduzir localmente

Python 3.10+; sem dependências externas. Na raiz:

```sh
python src/matching.py
python src/matching.py --threshold 50
python src/matching.py --matrix outra-matriz.json
python -m unittest discover -s tests -v
```

[Matriz experimental](experiments/rlw-002-matrix.json) · [Testes](tests/test_matching.py) · [Metodologia e limitações](docs/RESEARCH.md)

## Estado do laboratório

<img src="assets/roadmap.svg" alt="Registro e atribuição implementados; auditoria histórica pendente; validação com usuários e API são futuras possibilidades." width="100%" />

O próximo passo é documentar relações e decisões de elegibilidade do conjunto piloto. Uma API própria, análise acústica autorizada e experiências comunitárias ampliadas permanecem possibilidades, não entregas ou compromissos comerciais.

## Documentação

| Documento | Conteúdo |
|---|---|
| [Direção vigente v0.3](docs/CURRENT_DIRECTION.md) | Escopo e prioridades atuais |
| [Origem e princípios](docs/CONCEPT.md) | Da curiosidade à descoberta musical |
| [Regulamento experimental](docs/RULES.md) | Inscrição, elegibilidade e arbitragem |
| [Pesquisa e validação](docs/RESEARCH.md) | Evidências, protocolo e limites |
| [Experimentos](experiments/README.md) | Histórico das partidas |
| [Contribuições](CONTRIBUTING.md) | Participação aberta |
| [AGENTS.md](AGENTS.md) | Colaboração e revisão entre agentes |

## Independência e licença

Protótipo recreativo e de pesquisa, sem parceria ou endosso de plataformas, monetização planejada ou promessa de desenvolvimento contínuo. Não é um serviço de streaming. Não hospedamos áudio, não extraímos conteúdo e não dependemos de API de streaming. Os serviços de reprodução são externos; integrações futuras dependem de autorização aplicável. Código original sob [MIT](LICENSE); direitos de terceiros não são concedidos por essa licença.

A identidade visual é própria. Os SVGs são locais, estáticos e não contêm arte de capas, marcas de gravadoras ou logotipos de plataformas. Indicadores são registros dos experimentos, não telemetria em tempo real.

<div align="center"><sub>Record Label Wars · Open listening lab · Curadoria humana, engenharia aberta · <a href="https://github.com/GabsDevX">GabsDevX</a></sub></div>
