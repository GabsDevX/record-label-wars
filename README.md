<picture>
  <source media="(max-width: 600px)" srcset="assets/editorial/cover-mobile.svg">
  <img src="assets/editorial/cover.svg" alt="Record Label Wars — escuta comparativa, curadoria e algoritmos" width="100%">
</picture>

<p align="center"><code>Python 3.10+</code> &nbsp; <code>MIT</code> &nbsp; <code>Pesquisa musical aberta</code></p>

Record Label Wars é um laboratório aberto de experimentação musical que reúne descoberta de repertório, história da indústria fonográfica, curadoria, escuta comparativa e otimização combinatória.

O projeto surgiu durante uma investigação sobre aviação que me levou ao Lockheed JetStar de Elvis Presley. O interesse pela trajetória do artista, pela administração de sua carreira e por suas referências musicais levou-me a conhecer Roy Hamilton, cantor norte-americano de rhythm and blues e gospel cuja interpretação exerceu influência sobre Elvis, particularmente em suas baladas.

A intensidade vocal e a dramaticidade das interpretações de Hamilton despertaram minha lembrança de Evaldo Braga, cantor brasileiro conhecido como "O Ídolo Negro", que alcançou projeção nacional no início dos anos 1970 com seu repertório romântico. A afinidade que percebi entre os dois intérpretes despertou meu interesse pelas aproximações estéticas entre a música brasileira e a norte-americana, bem como pelas gravadoras que participaram da formação dessas tradições.

Dessa exploração surgiram as primeiras seleções comparativas, a elaboração de critérios curatoriais e, posteriormente, a investigação de métodos computacionais de seleção e emparelhamento de gravações.

Cada partida coloca frente a frente dois catálogos definidos por selo, período e, quando for o caso, país. As escalações são ouvidas em serviços de streaming licenciados; o repositório guarda os critérios, as escalações, a matriz de compatibilidade, o código e as pendências documentais. As playlists podem ser ouvidas sem ler mais nada. Quem quiser ir adiante encontra aqui o regulamento, os dados e a metodologia.

## Partidas e playlists

<img src="assets/editorial/rlw-001.svg" alt="RLW-001: Sun Records versus Chess Records, 1954–1959, 22 faixas; notas individuais 4,8 e 4,5." width="100%">

[▶ Sun Records](https://open.spotify.com/playlist/1I91FvwNp7GT2vRvBDQJe7) &nbsp; · &nbsp; [▶ Chess Records](https://open.spotify.com/playlist/7skDXFwPbz3AzZkC1pFrvO) &nbsp; · &nbsp; [Registro da partida](experiments/README.md#rlw-001--sun--chess-19541959)

O rockabilly e o rock and roll de Memphis contra o blues elétrico, o doo-wop e o R&B de Chicago, na segunda metade dos anos 1950. Onze artistas por lado, uma gravação por artista. Na escuta que encerrou a partida, Sun recebeu 4,8 e Chess 4,5. São notas de um único ouvinte, não um placar coletivo, e outras escutas da mesma seleção podem entrar no registro.

<img src="assets/editorial/rlw-002.svg" alt="RLW-002: Philips / Polydor (Brasil) versus Columbia / Epic (EUA), 1971–1973; 22 faixas." width="100%">

[▶ Philips / Polydor (BR)](https://open.spotify.com/playlist/60jvqMWapfyrHSNcI1fffV) &nbsp; · &nbsp; [▶ Columbia / Epic (EUA)](https://open.spotify.com/playlist/1ukdrPz3411V4DVRdXadHa) &nbsp; · &nbsp; [▶ Ouvir intercalado](https://open.spotify.com/playlist/6mijWmPLUiOatLceRoyw2V)

Dois recortes da indústria fonográfica entre 1971 e 1973: Philips/Polydor no mercado brasileiro e Columbia/Epic no norte-americano. A seleção brasileira vai de Evaldo Braga a Luiz Melodia, passando por MPB, soul, rock e canção romântica; a norte-americana vai de The Manhattans a Loggins & Messina, entre soul, rock, country e pop. São 11 artistas por lado, distribuídos em 11 rodadas de escuta comparativa. A playlist intercalada reúne as 22 faixas, em cerca de 84 minutos, na ordem original das escalações, sem otimização. O resultado final ainda não foi registrado, e a elegibilidade discográfica de cada fonograma está em auditoria.

[Escalações, critérios e histórico](experiments/README.md) · [Propor uma partida](https://github.com/GabsDevX/record-label-wars/issues/new)

## AD, RLW e CCE

O laboratório trabalha com duas formas de escuta, que compartilham um núcleo técnico:

- **AD — Associative Discovery:** descoberta a partir de relações explícitas entre gravações, artistas e contextos, sejam elas artísticas, históricas ou culturais. No desenho experimental original, uma gravação conhecida pelo ouvinte serve de âncora para uma desconhecida. A redescoberta de repertório esquecido é uma extensão proposta depois.
- **RLW — Record Label Wars:** confrontos curatoriais com recorte, escalação, regulamento versionado e julgamento humano. *Wars* designa rivalidade artística em sentido figurado; votação e placar são opcionais.
- **CCE — Competitive Catalog Engine:** o núcleo de elegibilidade, associação e emparelhamento, ainda em fase experimental. Se um dia se tornar API ou biblioteca autônoma, poderá ganhar nome próprio sem alterar a história do laboratório.

A parte difícil é traduzir a intenção de quem escuta em critérios explícitos sem confundir afinidade musical com superioridade artística. Selo, período, versão do fonograma e evidência documental determinam se uma gravação pode entrar em campo; descritores e pesos orientam com quem ela deve ser ouvida.

## Experimento de emparelhamento

<img src="assets/editorial/experiment.svg" alt="Matriz 11 × 11: sequencial 548; ótimo completo 612; com limiar 50, 527 pontos em sete pares." width="100%">

Na RLW-002, uma matriz de 121 escores curatoriais, com cada artista brasileiro avaliado contra cada artista norte-americano, alimenta uma atribuição bipartida de peso máximo. O protótipo resolve o problema por programação dinâmica exata e admite gravações sem par quando nenhum adversário atinge o limiar, em vez de completar a chave com confrontos fracos.

| Distribuição | Pontos | Pares |
|---|---:|---:|
| Sequencial | 548 | 11 |
| Ótimo completo | 612 | 11 |
| Limiar 50, pares opcionais | 527 | 7 |

O cálculo a partir da matriz é reproduzível; a geração dos escores, não, porque os descritores manuais originais não foram preservados. Os escores são ilustrativos: não houve análise acústica, treinamento de modelo nem validação com ouvintes, e a elegibilidade histórica das gravações segue em auditoria.

[Metodologia e resultados](docs/RESEARCH.md) · [Matriz JSON](experiments/rlw-002-matrix.json) · [Código](src/matching.py)

## Execução local

O código roda com Python 3.10 ou superior e não tem dependências externas.

```bash
git clone https://github.com/GabsDevX/record-label-wars.git
cd record-label-wars
python src/matching.py
python src/matching.py --threshold 50
python -m unittest discover -s tests -v
```

Outra matriz no mesmo formato pode ser avaliada com:

```bash
python src/matching.py --matrix outra-matriz.json
```

## Pesquisa em andamento

A próxima etapa é documentar as relações e a elegibilidade dos 22 fonogramas da RLW-002, que funcionam como conjunto piloto. Duas perguntas orientam o trabalho. A primeira é se uma curadoria apoiada em fontes e regras persistentes oferece algo que um assistente conversacional bem instruído não oferece. A segunda é se ouvir em pares, com ou sem moldura competitiva, altera de fato a experiência de descoberta.

| Documento | Conteúdo |
|---|---|
| [CONCEPT](docs/CONCEPT.md) | Origem do projeto e princípios |
| [CURRENT_DIRECTION](docs/CURRENT_DIRECTION.md) | Direção vigente e decisões posteriores aos documentos de concepção |
| [RULES](docs/RULES.md) | Regulamento das partidas |
| [RESEARCH](docs/RESEARCH.md) | Métodos, resultados, limitações e protocolos de validação |
| [Experimentos](experiments/README.md) | Registro das partidas e pendências documentais |
| [AGENTS](AGENTS.md) | Instruções para agentes de IA que trabalham no repositório |

## Contribuições

Há espaço para contribuições de naturezas diferentes. Quem ouviu uma partida pode registrar a própria avaliação ou uma descoberta que ela provocou. Quem conhece discografia pode corrigir uma data, um selo ou uma versão. Músicos podem propor descritores mais finos do que os usados na primeira matriz, e quem programa pode testar outros métodos de emparelhamento contra os mesmos dados.

O ponto de partida é [uma issue](https://github.com/GabsDevX/record-label-wars/issues/new); o [guia de contribuição](CONTRIBUTING.md) descreve formatos e cuidados. Por enquanto, o GitHub é o único espaço de colaboração: não há votação coletiva persistente nem aplicativo de escuta próprio.

---

Código original sob licença [MIT](LICENSE), que não abrange direitos de terceiros sobre gravações, obras, capas ou marcas. Projeto independente, sem afiliação com gravadoras ou plataformas e sem plano comercial em curso. As músicas são ouvidas em serviços externos licenciados (os links atuais apontam para o Spotify); o repositório não hospeda áudio, e o protótipo não usa API de streaming. A visibilidade pública das playlists para outras contas ainda não foi confirmada.

<sub>GabsDevX / Record Label Wars</sub>
