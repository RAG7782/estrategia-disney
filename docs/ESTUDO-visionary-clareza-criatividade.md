# Estudo — Visionary, integração com clareza, e instrumentalização do ato criativo

> **Status:** ESTUDO, não implementação. Documento de análise para decisão futura.
> **Data:** 2026-06-13
> **Escopo decidido pelo Renato:** (1) clareza — ambas as direções; (2) Alice — sentido e resolução confirmados; (3) criatividade — deep-research em andamento (task wa3eaixoi).

---

## Suposição crítica do estudo (declarada)

`clareza`/`clareza-pro` operam sobre **processos** (JTBD = "para que você *contrata* este processo"); `idea-forge` opera sobre **ideias/visões** ainda não-processo. Objetos diferentes em estágios diferentes do funil → integração **complementar, não redundante**. Confiança ~0.9 (o `clareza.md` é explícito: "é o passo que vem antes", "não é refinamento de artefato").

---

## §1 — Integração com clareza (AMBAS as direções)

A relação é de **encadeamento no funil cognitivo**, não sobreposição:

| Estágio | Objeto | Skill | Pergunta-âncora |
|---|---|---|---|
| Montante | ideia/sonho difuso | idea-forge (Visionary) | *o que eu quero?* |
| Meio | ideia → plano | idea-forge (Planner⇄Critic) | *como faço + o que falha?* |
| Jusante | plano → processo executável | clareza | *para que contrato este processo?* |

### Direção A (montante) — reusar GateClareza-1 no Visionary
O `clareza` tem o **GateClareza-1**: JTBD com 4 critérios programáticos (mensurável via regex de unidade; específico via NOT-vagueza; cliente identificável via substantivo-de-papel; DSSD-jtbd ≥ 0.30) + **rewrite loop de fricção decrescente** (3 tentativas, cada uma reduz fricção, depois escala a humano). Esse é exatamente o instrumento de **ancoragem de meta** que o Visionary precisa (ver §2). Reúso de mecanismo testado, não reinvenção.
- **Cuidado:** o JTBD da clareza é sobre *processo contratado*; a visão é sobre *estado-de-mundo desejado*. Vocabulário diferente → adaptar, não copiar literal.

### Direção B (jusante) — plano aprovado alimenta clareza
`idea-forge` produz PLANO APROVADO (`bridge_width ≥ θ`) → vira entrada da `clareza` como "processo a contratar". O A3 herda `bridge_width` + os `Verify:` como métricas de base. Mesmo padrão que clareza já tem com `/forja-pro` ("recebe o A3 como input").

### Redundância a EVITAR (o risco real)
Ambas têm "métricas + counter-metric" e gates. **Não fundir** os sistemas métricos: idea-forge mede *convergência interna da ideia* (`bridge_width`); clareza mede *adequação do processo ao JTBD* (IC). Métricas de objetos diferentes — passar o bastão, não unificar.

**Veredito (~0.85):** integração viável e desejável como **encadeamento bidirecional**, nunca fusão.

---

## §2 — Definição de meta no Visionary (mitigar Paradoxo de Alice)

**Sentido confirmado pelo Renato:** Paradoxo de Alice = visão sem destino verificável; o ciclo Planner⇄Critic pode otimizar com rigor (`bridge_width=1.0`) um alvo-fantasma. O `bridge_width` protege de *plano-com-furo*, NÃO de *visão-sem-destino*. Gap real.

**Tensão a respeitar:** forçar meta dura cedo demais mata a imaginação livre do Visionary (o artigo Disney: "corre solto"). Meta mensurável no início **contamina o estilo** — o erro que a arquitetura de papéis isolados existe para evitar.

**Resolução confirmada — separar DIREÇÃO de DESTINO MÉTRICO:**
- Visionary define **direção** (qualitativa, sensorial, ambiciosa) — continua livre.
- Um **gate de ancoragem** *entre* Visionary→Planner extrai dessa visão um **destino verificável** — sem tocar na visão. Não pergunta "qual sua meta?" (mata o sonho); pergunta "*essa visão, se realizada, é verificável como?*".
- **Consistência lógica:** a meta deriva do sonho, não o precede. O destino é fixado num ponto único (o gate) e vira invariante para todo o ciclo — então não há "o caminho alterando o destino" (a outra leitura de Alice).

**A estudar (decisão futura):** o gate de ancoragem deve ser (a) GateClareza-1 importado tal qual, (b) versão adaptada para "visão" vs "processo", ou (c) instrumento novo. Inclinação: **(b)**.

**Simetria reveladora:** idea-forge já tem **convergência instrumentada** (Critic/`bridge_width`); o gate de ancoragem + o motor de §3 completam o par dando **divergência + ancoragem instrumentadas**.

---

## §2.bis — Distribuição dos frameworks pelos papéis (DECIDIDO)

Decisões do Renato (2026-06-13), todas confirmadas:

| Decisão | Escolha | Razão |
|---|---|---|
| **Forma geral** | Distribuir pelos papéis atuais (não pipeline linear) | Reusa arquitetura de papéis isolados + bridge_width já validada |
| **Lateral como critério** | **Score paralelo** (0-1), fora do bridge_width | Preserva a parada-medida pura; sinaliza "baixa lateralidade" sem bloquear. Padrão counter-metric |
| **TRIZ no Planner** | **Sob demanda**, p/ cláusula de contradição | Planner invoca TRIZ (matriz + princípios) só quando o Critic aponta trade-off irresolvido (X vs Y). Ferramenta, não etapa fixa |

**Mapa final por papel:**
- **Visionary** ← SCAMPER + Conceptual Blending + recorte do Design Thinking (HMW) = motor de divergência
- **Planner** ← TRIZ sob demanda (resolve contradições que o Critic levanta)
- **Critério paralelo** ← Pensamento Lateral como score de divergência/originalidade (NÃO entra no bridge_width)

**Por que isto NÃO contradiz a Onda 1:** o bridge_width continua sendo a única autoridade de PARADA (convergência). O score de lateralidade é uma dimensão INFORMATIVA paralela — análoga à counter-metric da clareza: protege contra um modo de falha (convergir para o óbvio) sem ser a métrica de parada.

---

## §3 — Instrumentalizar o ato criativo (deep-research CONCLUÍDO — caveat de confiança)

> **CAVEAT G6 (honestidade de retrieval):** o deep-research retornou "25 claims refutadas / inconclusivo", mas isso é ARTEFATO TÉCNICO, não resultado: os verificadores falharam em formato (votos 0-0, `subagent without StructuredOutput`) → "refutado" = "não-confirmado por ausência de voto", NÃO "provado falso". As claims vêm de fontes acadêmicas reais (Cambridge AI-EDAM, arXiv 2024-2026) e foram lidas criticamente. Trato como **evidência de média-alta confiança**, sinalizada.

### Ontologia proposta (a debater)
O ato criativo do Visionary NÃO é geração aleatória — é **recombinação dirigida sob restrição relaxada**, em 3 operações hoje implícitas:
1. **Expansão** — possibilidades além do óbvio (divergência).
2. **Associação** — conectar domínios distantes (fonte da novidade real).
3. **Projeção sensorial** — tornar a possibilidade vívida o bastante para mobilizar ação.

Hoje isso roda por *fluência do LLM* (caixa-preta). Instrumentalizar = dar ao Visionary um **motor de divergência explícito**, simétrico ao que `bridge_width` deu ao Critic.

### Achados do deep-research (média-alta confiança, ver caveat)

| Achado | Confiança | Fonte | Impacto no desenho |
|---|---|---|---|
| SCAMPER+LLM bate criatividade de estudante humano; **supera em novidade (0.700 vs 0.452)** | média-alta | Cambridge AI-EDAM | confirma SCAMPER como motor de divergência |
| Problema central dos LLMs = **"premature convergence"** (satisfazem constraints cedo, podam exploração) | **alta** (múltiplas fontes) | arXiv 2512.23601 | **valida o Paradoxo de Alice** + o porquê de separar divergência de convergência |
| Divergência é **mensurável** por métricas verificáveis: diversidade semântica (cosine), **Vendi Score**, novelty-vs-baseline | **alta** | arXiv 2512.23601, 2606.00875 | **acha o análogo do bridge_width para o lado divergente** |
| **Nenhum framework único maximiza tudo** — combinar operadores | alta | arXiv 2606.00875 (IDEAFix) | valida combinar SCAMPER+Blending, não escolher um só |
| LLMs têm **teto de fixação** — mesmo com defixação, homogeneízam | alta | arXiv 2606.00875 | honestidade: o motor de divergência tem limite inerente |
| Fundamentação real = **Koestler (bisociação) + Guilford (divergent thinking) + Wallas (estágios)** — não só Fauconnier | média | arXiv 2504.20643 | refina a teoria: Blending não é a única base |
| **IDEAFix** instancia TRIZ/Design Thinking/SCAMPER como operadores de prompt discretos | média | arXiv 2606.00875 | confirma TRIZ instrumentalizável → suporta TRIZ→Planner |

### Síntese decidida — o PAR operacional

A pesquisa encontrou o par exato que o Renato pediu, espelhando a arquitetura já validada:

- **Motor de divergência (enumerável):** SCAMPER (7 operadores) + recombinação estruturada + HMW como formato de meta. No Visionary.
- **Métrica de divergência (verificável):** **Vendi Score / diversidade semântica** — o espelho do bridge_width. Esta é a métrica do **score paralelo de lateralidade** (§2.bis): mede se a visão diverge do óbvio, fora da parada.
- **Fundamentação teórica:** Koestler (bisociação) + Guilford (divergent vs convergent) + Wallas (estágios) + Conceptual Blending (mecanismo de fusão). Liga ao paper9/densidade semiótica.

> **Simetria completada:** convergência medida por `bridge_width` (Critic) ⇄ divergência medida por score de diversidade (Visionary). O idea-forge passa a ter AMBOS os lados instrumentados.

---

## Tese unificadora (ESTUDO COMPLETO)

`idea-forge` tinha a **convergência instrumentada** (Critic/`bridge_width`) mas a **divergência e a ancoragem livres**. O estudo fecha o sistema:

| Dimensão | Instrumento | Métrica | Papel |
|---|---|---|---|
| **Ancoragem** (anti-Alice) | gate de ancoragem (HMW/JTBD adaptado da clareza) | meta verificável | entre Visionary→Planner |
| **Divergência** | SCAMPER + Blending + recombinação | Vendi Score / diversidade semântica | Visionary |
| **Convergência** | crítica adversarial (cláusulas) | `bridge_width` ≥ 0.85 | Critic |
| **Resolução de contradição** | TRIZ sob demanda | (resolve cláusula de trade-off) | Planner |
| **Originalidade** (counter) | Pensamento Lateral | score paralelo, fora da parada | critério informativo |

Integração com clareza nas duas pontas: montante (ancoragem) + jusante (plano→processo).

## Estado das decisões
- ✅ §1 clareza — ambas as direções (encadeamento, não fusão)
- ✅ §2 Alice — direção livre / destino verificável extraído depois
- ✅ §2.bis distribuição — frameworks pelos papéis; lateral=score paralelo; TRIZ sob demanda
- ✅ §3 criatividade — SCAMPER+Blending (motor) + Vendi/diversidade (métrica) + Koestler/Guilford/Wallas (teoria)

## Pendências antes de QUALQUER implementação (G7)
- [ ] Decidir forma do gate de ancoragem (a=clareza tal qual / b=adaptado / c=novo). Inclinação: (b).
- [ ] Definir o cálculo concreto do score de divergência (Vendi precisa de embeddings — qual embedder? all-minilm local?).
- [ ] Re-rodar o deep-research com fix do StructuredOutput SE quiser verificação adversarial real das claims (atual = média confiança, não verificada).
- [ ] G7: apresentar plano de implementação → aguardar "ok" do Renato → só então codar.

> Nada aqui foi implementado na skill. Documento de estudo apenas.
