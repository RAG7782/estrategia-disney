# idea-forge

Forja uma ideia bruta num **plano de ação executável e testado** — não apenas a descreve.

Submete a ideia a três papéis de pensamento **em sequência** (a chave do método), cada um como sub-agente isolado:

1. **Visionário** — visão sem inibição (corre solto)
2. **Planejador** — plano de ação concreto, com critérios verificáveis e guarda anti-alucinação
3. **Crítico construtivo** — objeções como cláusulas decidíveis

O ciclo Planejador⇄Crítico itera ≥3 rodadas até convergir.

## Diferencial: convergência medida, não opinada

A maioria das ferramentas de ideação para quando "ficou bom" — opinião do agente. Aqui a parada é **enforçável**:

```
bridge_width = cláusulas_bloqueantes_resolvidas / cláusulas_bloqueantes_totais ≥ θ (0.85)
```

Cada objeção é um predicado falsificável contra o plano; cada critério de sucesso é um `Verify:` executável. Isto converte a parada de opinião do agente em **booleano auditável** — medido por `bridge_width.py` (núcleo determinístico testável sem LLM).

Validado empiricamente (N=5 ideias diversas): em **80% dos casos** o `bridge_width` sobe e *cai* antes de fechar de verdade — um plano que "parecia pronto" abria furo na rodada seguinte. O piso de 3 rodadas é o que impede aprovar um plano com furo. Ver `examples/`.

## Flags

- `--multi-model` — Crítico de 3 personas (Auditor / Cético / Advogado do Diabo) via têmpera multi-modelo. Amplifica a geração de objeções; **não** decide a parada.

## Estrutura

```
SKILL.md                     método + protocolo executável + KPIs
bridge_width.py              núcleo determinístico da métrica (selftest + doctests)
templates/                   os prompts isolados de cada papel
examples/                    execuções reais medidas (trajetória de bridge_width)
```

## Uso

Acionada por linguagem natural: *"transforma essa ideia em plano"*, *"valida essa ideia"*, *"tira isso do papel"*, *"estrutura esse projeto"*.

## Fundamentação

Modela a sequência cognitiva que **Walt Disney** usava para transformar visões em filmes — três modos de pensar *em sequência, não simultaneamente* (Sonhador / Realista / Crítico) — formalizada por **Robert Dilts & Todd Epstein**. A contribuição original aqui é **instrumentar essa sequência com uma parada por métrica auditável** (`bridge_width`), em vez de parar por impressão.

## Licença

Apache 2.0 — ver `LICENSE`.
