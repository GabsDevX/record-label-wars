<picture>
  <source media="(max-width: 600px)" srcset="assets/editorial/cover-mobile.svg">
  <img src="assets/editorial/cover.svg" alt="Record Label Wars — Music. History. Algorithms. O prazer de descobrir o próximo disco." width="100%">
</picture>

<p align="center"><code>Python 3.10+</code> &nbsp; <code>MIT</code> &nbsp; <code>Open music research</code></p>

**E se as gravadoras tivessem que escalar seus melhores artistas para uma partida?**

Record Label Wars é um laboratório open source sobre descoberta musical, curadoria histórica e algoritmos. Tudo começou com uma investigação sobre aviação, passou por Elvis Presley e Roy Hamilton e acabou numa comparação com Evaldo Braga. Daí vieram as seleções, as regras, as primeiras partidas e um problema de otimização.

Aqui você pode simplesmente ouvir uma experiência criada por outra pessoa, propor a sua ou investigar o código que organiza os confrontos.

## Na vitrola

<img src="assets/editorial/rlw-001.svg" alt="RLW-001: Sun Records versus Chess Records, 1954–1959, 22 faixas; notas individuais 4,8 e 4,5." width="100%">

[▶ Sun Records](https://open.spotify.com/playlist/1I91FvwNp7GT2vRvBDQJe7) &nbsp; · &nbsp; [▶ Chess Records](https://open.spotify.com/playlist/7skDXFwPbz3AzZkC1pFrvO) &nbsp; · &nbsp; [Registro da partida](experiments/README.md#rlw-001--sun--chess-19541959)

A energia do rock and roll de Memphis diante do blues e do R&B de Chicago. Onze artistas por lado. Na escuta original, Sun recebeu 4,8 e Chess 4,5. É a avaliação de um ouvinte, não um placar coletivo. E a sua?

<img src="assets/editorial/rlw-002.svg" alt="RLW-002: Philips / Polydor (Brasil) versus Columbia / Epic (EUA), 1971–1973; 22 faixas." width="100%">

[▶ Philips / Polydor (BR)](https://open.spotify.com/playlist/60jvqMWapfyrHSNcI1fffV) &nbsp; · &nbsp; [▶ Columbia / Epic (EUA)](https://open.spotify.com/playlist/1ukdrPz3411V4DVRdXadHa) &nbsp; · &nbsp; [▶ Ouvir intercalado](https://open.spotify.com/playlist/6mijWmPLUiOatLceRoyw2V)

Dois recortes da indústria fonográfica entre 1971 e 1973: Philips/Polydor no mercado brasileiro e Columbia/Epic no norte-americano. De Evaldo Braga a Luiz Melodia, a seleção brasileira percorre MPB, soul, rock e música romântica; de The Manhattans a Loggins & Messina, a seleção americana passa por soul, rock, country e pop. São 11 artistas por lado, em 11 rodadas de escuta comparativa. A playlist intercalada reúne 22 faixas em cerca de 84 minutos, na ordem original, não otimizada. Resultado final em aberto; elegibilidade discográfica ainda em auditoria.

[Escalações, critérios e histórico](experiments/README.md) · [Propor uma experiência](https://github.com/GabsDevX/record-label-wars/issues/new)

## Por trás da seleção

O projeto explora duas experiências e um núcleo tecnológico:

- **AD — Associative Discovery:** descobrir e redescobrir gravações por relações artísticas, históricas ou culturais explícitas.
- **RLW — Record Label Wars:** organizar confrontos curatoriais, com recortes, escalações, regras e interpretação humana. *Wars* é rivalidade musical, e a competição é opcional.
- **CCE — Competitive Catalog Engine:** núcleo em desenvolvimento para elegibilidade, associação e otimização. Uma eventual API poderá ter identidade independente; por enquanto, estamos experimentando.

O desafio é transformar a intenção de quem escuta em critérios explícitos, sem confundir afinidade musical com superioridade artística. Gravadora, período, versão do fonograma e evidência documental podem definir elegibilidade; descritores e pesos podem orientar a associação.

## O primeiro experimento

<img src="assets/editorial/experiment.svg" alt="Matriz 11 × 11: sequencial 548; ótimo completo 612; com limiar 50, 527 pontos em sete pares." width="100%">

Para o RLW-002, uma matriz de 121 escores curatoriais alimenta uma atribuição bipartida de máximo peso. O protótipo utiliza programação dinâmica exata. Também permite deixar gravações sem par, em vez de forçar confrontos abaixo do limiar.

| Distribuição | Pontos | Pares |
|---|---:|---:|
| Sequencial | 548 | 11 |
| Ótimo completo | 612 | 11 |
| Limiar 50, pares opcionais | 527 | 7 |

O cálculo é reproduzível. Os descritores manuais originais não estão disponíveis, portanto a geração dos escores não é reproduzível. A matriz é ilustrativa; não houve análise acústica, modelo treinado ou validação com ouvintes. A elegibilidade histórica das gravações continua em auditoria.

[Metodologia e resultados](docs/RESEARCH.md) · [Matriz JSON](experiments/rlw-002-matrix.json) · [Código](src/matching.py)

## Quick start

Clone o repositório e execute com Python 3.10+; nenhuma dependência externa.

```bash
git clone https://github.com/GabsDevX/record-label-wars.git
cd record-label-wars
python src/matching.py
python src/matching.py --threshold 50
python -m unittest discover -s tests -v
```

Para testar outra matriz no mesmo formato:

```bash
python src/matching.py --matrix outra-matriz.json
```

## Pesquisa aberta

O próximo passo é documentar relações e elegibilidade dos fonogramas do piloto. Queremos investigar se uma curadoria com fontes e regras persistentes agrega valor frente a um assistente conversacional, e se ouvir em pares ou em formato competitivo muda a experiência de descoberta.

| Para explorar | Arquivo |
|---|---|
| Origem e direção atual | [CONCEPT](docs/CONCEPT.md) · [CURRENT_DIRECTION](docs/CURRENT_DIRECTION.md) |
| Regras das partidas | [RULES](docs/RULES.md) |
| Métodos, evidências e validação | [RESEARCH](docs/RESEARCH.md) |
| Registro de escuta | [Experimentos](experiments/README.md) |
| Colaboração entre agentes | [AGENTS](AGENTS.md) |

## Contribua com a próxima faixa

Um ouvinte pode registrar uma descoberta. Um colecionador pode corrigir uma referência discográfica. Um músico pode propor descritores. Um desenvolvedor pode experimentar outro método de emparelhamento.

[Abra uma issue](https://github.com/GabsDevX/record-label-wars/issues/new) ou consulte [CONTRIBUTING.md](CONTRIBUTING.md). O GitHub é nosso ambiente de colaboração inicial; não há votação coletiva persistente nem aplicativo de escuta próprio.

---

Código original sob [MIT](LICENSE). Projeto independente, sem afiliação ou plano comercial vigente. As músicas são ouvidas em serviços externos licenciados; os links atuais apontam ao Spotify. Não hospedamos áudio nem usamos API de streaming neste protótipo. A disponibilidade pública das playlists não foi confirmada para terceiros. Os direitos de terceiros não são abrangidos pela licença.

<sub>GabsDevX / Record Label Wars · A diversão vem primeiro.</sub>
