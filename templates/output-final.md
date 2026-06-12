# Estratégia de Criatividade Disney — Resultado

> Sonho: **{TITULO_DO_SONHO}**
> Rodadas executadas: **{N_RODADAS}** · `bridge_width` final: **{BRIDGE_WIDTH_FINAL}** (θ=0.85) · Veredito: **{VEREDITO}**
> Crítico: **{MODO_CRITICO}** (solo / multi-persona) · Cláusulas únicas geradas: **{N_CLAUSULAS}** · Afirmações quantitativas com fonte: **{PCT_FONTE}%** (meta 100%)

---

## 🌟 A VISÃO (Sonhador)
{VISAO}

---

## 🛠️ O PLANO APROVADO (Realista, após {N_RODADAS} rodadas)

### Fases e passos
{PLANO_FINAL_FASES}

### Recursos
{RECURSOS}

### Cronograma
{CRONOGRAMA}

### Critérios de evidência (como saber que deu certo)
{CRITERIOS_EVIDENCIA}

---

## 🔄 HISTÓRICO DE RODADAS (como o plano foi temperado)

| Rodada | `bridge_width` | Cláusulas bloqueantes (Crítico) | Cláusulas fechadas (Realista) | Status |
|--------|----------------|----------------------------------|-------------------------------|--------|
{LINHAS_HISTORICO}

> A coluna `bridge_width` é o KPI da execução: deve subir rodada a rodada até ≥ θ. Estagnação por 2 rodadas com cláusula `[FUNDAMENTAL]` = parada D (sonho a revisar).

---

## ⚠️ RISCOS RESIDUAIS (objeções que sobreviveram)
{RISCOS_RESIDUAIS}

> Nenhum plano é perfeito. Estes são os riscos conhecidos e aceitos — monitore-os.

---

## ✅ VEREDITO
{VEREDITO_DETALHE}

- **APROVADO** — `bridge_width ≥ 0.85` sem cláusula bloqueante falsa; plano sólido e pronto para execução.
- **APROVADO COM RESSALVAS** — teto de 5 rodadas atingido; `bridge_width` final = {BRIDGE_WIDTH_FINAL}; cláusulas não-fechadas listadas como riscos residuais.
- **SONHO A REVISAR** — `bridge_width` estagnado por cláusula `[FUNDAMENTAL]`; o problema está na visão, não na execução. Recomendação de como ajustar o sonho: {AJUSTE_SONHO}

---

## ▶️ Próximo passo concreto
{PRIMEIRO_PASSO}

---

## 🧠 Instrumentação (rastro de qualidade)
- **Gate de densidade (P4):** devoluções por baixa densidade nesta execução: {N_DEVOLUCOES_DENSIDADE} (rodadas de Crítico economizadas)
- **Loop AIP (P5):** intenção pendente fechada? {INTENT_FECHADA} {INTENT_ID}
- **Sentinel (P6):** afirmações quantitativas com fonte: {PCT_FONTE}% (meta 100%)
