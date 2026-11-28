# CCE — Elegibilidade documental 0.1.0

O módulo [eligibility.py](../src/eligibility.py) avalia um candidato contra uma política declarada de período e selos. A entrada JSON registra afirmações sobre um lançamento proposto, com fonte e estado de revisão. O resultado inclui as evidências usadas em cada critério, valores divergentes, versão e decisão.

```bash
python src/eligibility.py --input experiments/rlw-002-eligibility.json
python -m unittest discover -s tests -v
```

## Semântica

Os quatro critérios são ano do lançamento, selo, condição de lançamento original e correspondência da gravação. PASS e FAIL são avaliações condicionais dos valores fornecidos; CONFLICT significa que as alternativas não conduzem à mesma decisão, MISSING significa ausência de evidência e UNRESOLVED indica um selo fora da lista cuja filiação ainda pode ser elegível.

ELIGIBLE exige PASS e revisão humana declarada em todos os critérios. INELIGIBLE exige pelo menos um FAIL com todas as evidências daquele critério revisadas. Os demais casos ficam PENDING. O atributo reviewed é uma declaração humana, não uma certificação automática; o programa não verifica URLs, independência das fontes ou autenticidade do áudio. A decisão é por candidato e lançamento proposto, não homologação da equipe. Um ano pode permanecer divergente mesmo que todas as alternativas estejam no recorte. O resultado conserva essa divergência.

O conjunto piloto usa as 22 gravações já registradas na matriz RLW-002. Apenas o caso de Evaldo Braga contém três afirmações previamente relatadas no arquivo de experimentos, ainda não revisadas neste módulo. Os demais candidatos começam sem evidências. A política declara os selos das seleções existentes para fins de teste, sem presumir vínculo societário ou resolver a Emenda 001. A aceitação de subsidiárias, selos irmãos, escalações, reabertura e congelamento requer módulos posteriores; a política não altera o regulamento.

Os testes unitários usam registros sintéticos. O caso real permanece pendente, mesmo quando o ano e o selo são compatíveis com o recorte. O motor não pesquisa fontes automaticamente, não gera descritores ou playlists, não chama IA ou Spotify e não altera a matriz de emparelhamento.
