# estrategia-disney

Skill que **executa de fato** a Estratégia de Criatividade Disney (Robert Dilts & Todd Epstein, modelando Walt Disney) — não apenas a descreve.

Submete uma ideia/sonho a três estilos de pensamento **em sequência** (a chave do método), cada um como sub-agente isolado:

1. **Sonhador** — visão sem inibição (corre solto)
2. **Realista** — plano de ação executável, com Sentinel anti-alucinação
3. **Crítico construtivo** — objeções como cláusulas decidíveis

O ciclo Realista⇄Crítico itera ≥3 rodadas até convergir.

## Diferencial: convergência medida, não opinada

A parada do ciclo **não** é "o Crítico aprovou" (priming). É enforçável:

```
bridge_width = cláusulas_bloqueantes_resolvidas / cláusulas_bloqueantes_totais ≥ θ (0.85)
```

Cada objeção é um predicado falsificável contra o plano; cada critério de sucesso é um `Verify:` executável. Isto converte a parada de opinião do agente em **booleano auditável**.

## Flags

- `--multi-model` — Crítico de 3 personas (Auditor Constitucional / Cético Pragmático / Advogado do Diabo) via têmpera multi-modelo. Amplifica a geração de objeções; não decide a parada.

## Estrutura

```
SKILL.md                         método + protocolo executável + KPIs
templates/
  prompt-sonhador.md             papel 1 (sem âncora restritiva)
  prompt-realista.md             papel 2 (Sentinel + Verify executável)
  prompt-realista-revisao.md     papel 2 em revisão (alimenta bridge_width)
  prompt-critico.md              papel 3 (cláusula decidível + multi-persona)
  output-final.md                artefato consolidado + instrumentação
```

## Origem

Modelada a partir de dois artigos de Reg Connolly (Pegasus NLP / Golfinho), e auditada/refatorada sob os frameworks CMP (Cognitive Metaprogramming), FI (Framework Injection) e AIP (Artisanal Intelligence Program).

## Licença

Apache 2.0 — ver `LICENSE`.
