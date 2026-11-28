# Instruções para agentes

Estas instruções valem para qualquer agente de IA que proponha ou implemente mudanças neste repositório.

## Leitura obrigatória

Antes de propor ou implementar mudanças, leia `README.md`, `docs/CURRENT_DIRECTION.md`, `docs/RULES.md`, `docs/RESEARCH.md` e `experiments/README.md`.

## Escopo e evidência

- O escopo atual é definido pela direção aprovada pelo mantenedor em `docs/CURRENT_DIRECTION.md`. Os PDFs v0.1 e v0.2 e os registros antigos documentam a evolução do projeto; não restaure decisões superadas apenas para reproduzir um documento histórico.
- Em caso de conflito entre fontes, documente a divergência, a data, a fonte e a decisão proposta. Não silencie nem reescreva a evidência histórica. Mudanças de direção exigem aprovação humana.
- Separe fato confirmado, relato, hipótese, avaliação subjetiva e resultado de simulação. Não invente fontes, datas, vínculos ou resultados.
- Preserve o experimento original e a matriz de 121 escores. Uma nova matriz ou metodologia recebe nova versão. Documente alterações, parâmetros, limiares e resultados.

## Fluxo de trabalho

- Trabalhe em branches e pull requests. Revise o diff real, rode os testes quando possível, declare o que não foi executado e não faça merge sem autorização do mantenedor.
- ChatGPT e Claude podem alternar entre implementação e revisão independente; a decisão final é do mantenedor.

## Limites

- Não expanda o projeto para uma startup, para integração obrigatória com streaming ou para análise acústica sem decisão explícita do mantenedor.
- Não hospede áudio protegido, não colete dados de plataformas sem autorização e não exponha material privado ou credenciais.
- Mantenha o código simples e a experiência divertida.

## Documentação

A documentação é escrita na voz do mantenedor e se dirige a leitores humanos: pesquisadores, desenvolvedores, músicos e entusiastas. Cada arquivo tem um registro próprio: o README apresenta o projeto, `docs/RULES.md` é normativo, `docs/RESEARCH.md` é metodológico, `experiments/README.md` é histórico e curatorial, e este arquivo é operacional. Evite tom de resposta conversacional, advertências repetidas e frases de efeito. Revisões de linguagem não alteram regras, resultados, algoritmos ou decisões.
