---
name: estrategia-disney
description: >
  Executa de fato a Estratégia de Criatividade Disney (Robert Dilts & Todd Epstein,
  modelando Walt Disney): submete uma ideia, sonho ou plano a TRÊS estilos de
  pensamento em SEQUÊNCIA — Sonhador (visão sem inibição), Realista (plano de ação
  executável) e Crítico construtivo (falhas e brechas) — em vez de simultaneamente,
  que é o que produz o "pensamento embaralhado" que mata grandes ideias. A skill não
  apenas instrui: encarna cada papel como sub-agente isolado (separação espacial real),
  roda 1 passagem completa Sonhador→Realista→Crítico e depois itera o ciclo
  Realista⇄Crítico por no mínimo mais 2 rodadas (≥3 no total) até convergir num plano
  que o Crítico aprove — ou retorna ao Sonhador se nenhum plano viável emergir. Use
  quando o usuário pedir "estratégia Disney", "técnica Disney", "sonhador realista
  crítico", "transforme essa ideia em plano", "valide meu sonho", ou trouxer uma ideia
  grande/ambiciosa que precisa virar plano executável e robusto. A convergência é medida
  por `bridge_width` (cláusulas decidíveis resolvidas/totais ≥ 0.85), não por opinião do
  agente; flag `--multi-model` aciona Crítico de 3 personas via têmpera Forja.
---

# Skill: Estratégia de Criatividade Disney

> *"Walt usava os três estilos — mas em sequência, não ao mesmo tempo. É só isso que separa quem realiza de quem apenas sonha."*

---

## 1. Origem e fundamento

A Estratégia de Criatividade Disney foi modelada por **Robert Dilts e Todd Epstein** (trainers de PNL da costa oeste dos EUA, *Skills for the Future*, Meta Publications, 1993; *Tools for Dreamers*). Eles observaram que Walt Disney transformava ideias visionárias em filmes de animação alternando entre **três personagens internos** que um de seus animadores descreveu assim: *"havia, na verdade, três Walts diferentes — o sonhador, o realista e aquele que destrói. Você nunca sabia qual deles estaria na reunião."*

A descoberta central — e a única coisa que faz a técnica funcionar — é **a sequência**:

- A maioria das pessoas usa os três estilos **simultaneamente**, jogando tudo na mesma panela: o Crítico mata o sonho antes do Realista planejá-lo, e o resultado é pensamento confuso, desânimo e inação. Parece autossabotagem; é só receita mal seguida.
- Disney usava os três **um de cada vez**, em ordem, cada um em seu próprio espaço mental. Isso produz ação.

A metáfora-mestra é a **receita de cozinha**: o mesmo cozinheiro, com os mesmos ingredientes, produz uma bagunça se joga tudo na panela ao mesmo tempo, e uma refeição deliciosa se cozinha cada ingrediente na ordem que salienta seus sabores. A Estratégia Disney é a receita que separa os três estilos de pensar para que cada um contribua sem contaminar os outros.

---

## 2. Os três papéis (e a regra de interação)

| Papel | Pergunta-mãe | Postura | Fala com |
|---|---|---|---|
| **Sonhador** | *O que eu quero?* | Imaginação solta, sem inibição, como se tudo fosse possível. Foco em visão e benefícios. | — (roda sozinho, 1ª passagem) |
| **Realista** | *Como faço isso acontecer?* | Age **como se** o sonho fosse totalmente viável. Plano de ação detalhado, gerenciável, com recursos e evidências. | Sonhador (recebe a visão) e Crítico (recebe objeções) |
| **Crítico construtivo** | *O que pode dar errado?* | Procura falhas, brechas, faltas, objeções, partes afetadas. Construtivo, **não** destrutivo. | **Só o Realista** — nunca ataca o Sonhador diretamente |

**Regra de ouro da interação (do artigo original):** o Crítico **só interage com o Realista, nunca com o Sonhador**. Ele encontra os pontos fracos e **devolve a resolução ao Realista** — ele aponta o problema, não reescreve o plano. O Sonhador só é reconvocado em último caso (§4, parada D).

---

## 3. Por que ≥3 rodadas — justificativa do número

O artigo é explícito: *"se é realmente um grande sonho, ele provavelmente vai exigir um número de ciclos entre Crítico e Realista. Isso é ótimo — mostra que você está apontando para ousar."*

Mapeando isso para um número operacional e defensável:

- **Rodada 1 = passagem completa** Sonhador → Realista → Crítico. É a única em que o Sonhador participa. Produz a visão + o 1º plano + a 1ª leva de objeções.
- **Rodadas 2 e 3 = ciclo fechado Realista ⇄ Crítico.** O Realista revisa o plano **(não o sonho)** à luz das objeções; o Crítico avalia o plano revisado. Uma única revisão (rodada 2) quase sempre só resolve as objeções de superfície e introduz novas; é preciso **pelo menos uma segunda revisão (rodada 3)** para o plano estabilizar. Daí o piso de **3 rodadas**.
- **Parada não é fixa — é por convergência.** O ciclo continua além de 3 se o Crítico ainda tiver objeções bloqueantes, e para antes do teto quando o Crítico "aprova". Teto de segurança: **5 rodadas** (depois disso, ou o plano é sólido, ou o problema é o sonho — voltar ao Sonhador).

Resumo dos critérios de parada (§4) garantem que o número seja **≥3 e adaptativo**, nunca teatro de rodadas vazias.

---

## 4. Critério de parada ENFORÇÁVEL — `bridge_width`, não "o Crítico aprovou"

> **Por que isto existe.** A versão ingênua deste método para o ciclo quando "o Crítico aprova". Mas *"aprovou"* é uma opinião do agente em linguagem natural — não é auditável, não é reprodutível, e é exatamente o **priming** que se disfarça de **enforcement**. A parada por opinião deixa a skill cega: ela performa o método sem medir o método. A correção é medir.

### 4.1 A métrica de fechamento

Cada objeção do Crítico é emitida como **cláusula decidível** (ver §5 e `prompt-critico.md`): um predicado que é verdadeiro ou falso contra o PLANO, não uma impressão. Ao fim de cada rodada de revisão do Realista, computa-se:

```
bridge_width = objeções_bloqueantes_resolvidas / objeções_bloqueantes_totais
```

Onde "resolvida" significa: a cláusula que era falsa contra o PLANO anterior agora é **verdadeira contra o PLANO revisado** — verificável relendo o plano, sem precisar perguntar ao agente se ele "acha que está bom". Esse é o mesmo objeto medido na prova-mãe EC-103/2019 (`bridge_width = 0.88` = regras enforçáveis / totais); aqui o objeto é objeções fechadas / total.

- **θ (limiar de convergência) = 0.85** por padrão — calibrado na faixa da prova EC-103 (0.88). Ajustável por sonho de altíssima consequência (subir para 0.95).
- O numerador e o denominador são **contagens explícitas** que aparecem no relatório final (§ HISTÓRICO). Não há "achei que convergiu".

### 4.2 Regras de parada (avaliadas a partir da rodada 3)

- **A — Convergência (sucesso):** `bridge_width ≥ θ` E nenhuma objeção bloqueante *nova* introduzida nesta rodada → **PLANO APROVADO**, encerra.
- **B — Piso mínimo:** nunca encerrar antes da rodada 3, mesmo com `bridge_width = 1.0` na rodada 2 — a rodada 3 confirma estabilidade (uma rodada pode fechar objeções e abrir outras).
- **C — Teto de segurança:** atingiu 5 rodadas → encerra com o melhor `bridge_width` alcançado e lista honesta de objeções não-fechadas como riscos residuais.
- **D — Sonho inviável:** se `bridge_width` **estagna** (não sobe por 2 rodadas consecutivas) porque há objeção `[BLOQUEANTE][FUNDAMENTAL]` que nenhum plano resolve (o problema está na visão, não na execução) → **reconvocar o Sonhador**. Só acionar D com certeza de inviabilidade — é a saída honesta que o artigo prevê ("avaliar o sonho e reconhecer que não é viável").

> **KPI da skill** (registre no relatório): `bridge_width` por rodada. Baseline da versão por-opinião = não-medido (0.0 instrumentável). Meta = ≥ θ. Isto converte a parada de subjetiva em **booleano auditável** — o ganho central desta refatoração.

### 4.3 Crítico multi-persona (têmpera) — opcional, flag `--multi-model`

Um único Crítico tem ponto cego correlacionado ao próprio modelo: ele não vê o que seu próprio viés esconde. Quando acionado com `--multi-model`, o papel Crítico deixa de ser um sub-agente e passa a ser **três personas de ataque independentes** via `~/.aiox/tools/forja_tempera_multimodel.py`:

- **Auditor Constitucional** — coerência interna, premissas, contradições.
- **Cético Pragmático** — viabilidade prática, recursos, execução no mundo real.
- **Advogado do Diabo** — o caso adversarial mais forte contra o plano.

**Contrato de acoplamento (não-negociável):** a Forja gera *ataques em prosa + IC composto*; ela **não decide a parada**. Cada ataque com severidade material é **traduzido para uma cláusula decidível** (§4.1) e entra no mesmo numerador/denominador do `bridge_width`. A Forja amplifica a *geração* de objeções; a *medição* continua sendo o booleano de cláusulas. Isto preserva a Onda 1 intacta.

**Invocação** (respeita a REGRA DE MODELOS do CLAUDE.md — instruction-followers para JSON estrito, nunca reasoning-models):
```bash
FORJA_LLM_URL="http://localhost:8001/v1/chat/completions" \
FORJA_MODELS="groq-fast,groq-qwen,ollama-gemma4-cloud" \
python3 ~/.aiox/tools/forja_tempera_multimodel.py --perfil produto --stdin   # PLANO via stdin
# rode --dry primeiro para validar rotas vivas sem gastar chamadas
```

**KPI de P3 — catch-rate:** nº de cláusulas bloqueantes *únicas* por rodada com multi-persona vs. Crítico solo. Meta: **≥ +30% objeções distintas** (a diversidade de modelo cobre falhas que a redundância não cobre). Estimativa calibrada (~0.75): a Forja já mediu ganho de diversidade em outros artefatos, não *nesta* skill — medir na primeira execução real.

**Degradação graciosa:** se OmniRoute/LiteLLM estiver fora (`--dry` retorna 0 rotas vivas), a skill **avisa ao usuário** ("multi-model indisponível — Crítico solo nesta rodada") e segue com o Crítico single-agent. Nunca bloqueia o ciclo — falha de infra não pode matar a estratégia.

### 4.4 Gate de densidade (P4) — rejeitar artefato vago antes de gastar rodada

> **Honestidade epistêmica.** A hipótese σ↔qualidade (densidade semiótica prediz qualidade de output) é sua, e ainda está em formalização (paper9, lacuna σ↔qualidade). **Não existe medidor numérico de σ fechado** em `~/.aiox/tools/` — portanto NÃO finjo um número. Este gate é **qualitativo e leve**, não um falso-σ.

Antes de gastar uma rodada cara de Crítico, aplique um **checklist de densidade** à VISÃO (saída do Sonhador) e ao PLANO v1 (saída do Realista):

- VISÃO: tem imagem sensorial concreta E benefício específico E "o que significa para mim"? Ou é genérica ("quero ter sucesso")?
- PLANO: cada passo tem o-quê + por-quê + `Verify:` executável? Ou são bullets vagos ("fazer marketing")?

Decisão do gate:
- **Denso o bastante → bypass automático**, segue direto pro Crítico (gate não cobra imposto quando o artefato já é bom).
- **Abaixo do piso → devolve ao papel de origem UMA vez** com o ponto específico a adensar (acopla `/lapidacao` se o usuário quiser têmpera de densidade). Reentrega obrigatória.

**KPI de P4: rodadas economizadas** = nº de devoluções no gate que teriam virado rodada de Crítico desperdiçada. Estimativa (~0.6): a relação σ→menos-rodadas é plausível mas não-provada *nesta* skill; o gate é barato e reversível, então o risco de implementá-lo é baixo mesmo se o ganho for menor que o esperado.

### 4.5 Fechamento de loop AIP (P5) — a ideia que era intenção pendente

O output da skill morre na sessão se não for persistido. Se o sonho processado **era uma intenção pendente rastreada** (aparece em `pending_intentions_hint` no boot, ex: um `[AIP]`), ao encerrar com veredito APROVADO grave:

```python
im_enc(
    experience="Estratégia Disney concluída: '<sonho>' → PLANO APROVADO (bridge_width=<X>)",
    tags="estrategia-disney plano-aprovado <dominio>",
    resolves_intent="intent_XXXXXXXX"   # o ID da intenção que este plano cumpre
)
im_mw_update(node_id="<id retornado>", delta=+0.05)   # plano útil sobe de tier
```

**KPI de P5: % de execuções que fecham intenção** = quando a ideia era intenção rastreada, a skill a marca `fulfilled` em 100% dos casos APROVADO. Reduz latência cognitiva de re-descoberta entre sessões (a intenção não fica órfã ressurgindo a cada boot). **Afirmação** — o contrato `resolves_intent` está confirmado no CLAUDE.md, não é estimativa.

---

## 5. Execução — fazer a estratégia ACONTECER

Esta skill **encarna cada papel**, não apenas descreve. A separação espacial que o artigo pede (ficar de pé em lugares diferentes para cada estilo) é implementada como **isolamento de contexto**: cada papel roda como um sub-agente independente via o tool `Agent`, que não vê o raciocínio dos outros papéis — só recebe o artefato que lhe cabe. Isso reproduz fielmente o "lugar separado" e impede a contaminação simultânea dos estilos.

### Preparação (faça antes de invocar os papéis)

1. **Capture o sonho.** Se o usuário não deu uma ideia clara, pergunte: *"Qual é o sonho/ideia/plano que vamos passar pela Estratégia Disney?"*. Confirme que é algo grande o bastante para exigir a zona de imaginação — se for trivial, avise que a técnica é overkill.
2. **Anuncie o plano de execução** ao usuário em 2-3 linhas: rodada 1 completa + ≥2 ciclos Realista⇄Crítico, com parada por convergência.

### Rodada 1 — passagem completa

**Passo 1.1 — SONHADOR** (sub-agente isolado). Prompt em `templates/prompt-sonhador.md`. Responde às perguntas:
- O que eu quero? O que vou estar fazendo — e onde?
- Quando começo? Por quê?
- Quais os benefícios de alcançar isso? O que significa para mim como pessoa?
- Como beneficia quem está próximo de mim?
→ Saída: **VISÃO** (rica, sensorial, sem inibição). Apresente ao usuário antes de seguir.
→ **Gate de densidade (§4.4)**: VISÃO genérica é devolvida ao Sonhador uma vez para adensar; VISÃO concreta passa direto.

**Passo 1.2 — REALISTA** (sub-agente isolado, recebe SÓ a VISÃO). Prompt em `templates/prompt-realista.md`. Agindo como se o sonho fosse viável:
- Como fazer acontecer? Quais as partes/seções principais e em que ordem se seguem?
- Que passos para cada segmento? Por que cada passo é necessário?
- Que recursos (tempo, pessoas, dinheiro)?
- O que vou ver/ouvir como prova de que cada pedaço — e o sonho inteiro — foi alcançado?
→ Saída: **PLANO v1**. Cada critério de evidência é emitido como **`Verify:` executável** (P2), não como prosa: um teste observável que retorna verdadeiro/falso (ex: `Verify: 100 inscritos pagos no checkout até D+30 — conferível no painel Stripe`), nunca `"vou saber que deu certo quando estiver indo bem"`. Isto habilita o G4 do AIP — sucesso só se declara com prova programática — e dá ao Crítico um objeto decidível para atacar.

> **Sentinel anti-alucinação (P6).** O Realista age *como se* o sonho fosse viável — mas isso é licença para otimismo de **plano**, não para **fabricar fatos**. Todo número (orçamento, prazo, conversão, headcount) precisa de origem: dado real fornecido pelo usuário, ou marcado `[estimativa]` com a base do palpite. Recurso inventado com precisão falsa ("R$ 4.200/mês em ads" sem fonte) é alucinação que o Crítico vai atacar e que infla `bridge_width` artificialmente. **KPI de P6: % de afirmações quantitativas com fonte ou tag `[estimativa]` = 100%.** Fecha o failure-mode "plano plausível porém fabricado".

→ **Gate de densidade (§4.4)**: PLANO com bullets vagos é devolvido ao Realista uma vez para concretizar; PLANO denso passa direto ao Crítico.

**Passo 1.3 — CRÍTICO** (sub-agente isolado, recebe SÓ o PLANO v1). Prompt em `templates/prompt-critico.md`. Se a flag `--multi-model` estiver ativa, este passo roda via têmpera de 3 personas (§4.3) e os ataques são traduzidos em cláusulas; caso contrário, roda como Crítico single-agent. Perguntas-guia:
- Quais os pontos fracos? O que falta? O que é inadequado?
- Que problemas podem ocorrer? Quem objeta / é afetado desfavoravelmente?
- Quando/onde pode não funcionar ou não ser desejável? Mais alguma deficiência?
→ Saída: **OBJEÇÕES v1**. Cada objeção é uma **cláusula decidível** (P1): um predicado falsificável contra o PLANO (ex: `[BLOQ] CLÁUSULA: não há recurso alocado para tráfego nos meses 1-3 → FALSO no plano`), marcada `[BLOQUEANTE]` ou `[REFINAMENTO]`, e `[FUNDAMENTAL]` se atingir a viabilidade do próprio sonho. O Crítico **não** propõe a solução — só aponta. Cláusula sem predicado verificável é desabafo, é rejeitada.

### Rodadas 2..N — ciclo Realista ⇄ Crítico

Repita, aplicando os critérios de parada da §4:

- **REALISTA revisa** o PLANO (jamais o sonho) à luz das OBJEÇÕES da rodada anterior → **PLANO vN**. Prompt: `templates/prompt-realista-revisao.md`. Para cada cláusula, ele torna o predicado **verdadeiro no plano** (mudança concreta) ou justifica por que já era verdadeiro (refutação fundamentada).
- **CRÍTICO reavalia** o PLANO vN, recomputando cada cláusula contra o plano revisado → **OBJEÇÕES vN** + novas cláusulas, se houver.
- **Compute `bridge_width`** = bloqueantes resolvidas / bloqueantes totais (§4.1). Ao fim da rodada (≥3), avalie parada A/B/C/D contra θ=0.85.

A cada rodada, mostre ao usuário um resumo compacto e **numérico**: nº da rodada, `bridge_width` (ex: `0.71 → 0.88`), cláusulas fechadas, cláusulas novas, status (convergindo / estagnado).

### Encerramento

Produza o **artefato final** (`templates/output-final.md`):
- **A VISÃO** (do Sonhador, intacta)
- **O PLANO APROVADO** — passos numerados, recursos, cronograma, cada AC com seu `Verify:` executável
- **HISTÓRICO DE RODADAS** — `bridge_width` por rodada + o que cada ciclo fechou (prova de que o plano foi temperado, não improvisado)
- **RISCOS RESIDUAIS** — cláusulas não-fechadas no encerramento (honestidade: nenhum plano é perfeito)
- **VEREDITO** — APROVADO (`bridge_width ≥ θ`) / APROVADO COM RESSALVAS (teto atingido, `bridge_width` final reportado) / SONHO A REVISAR (parada D)

**Fechamento de loop AIP (§4.5, P5).** Se o sonho era intenção pendente rastreada E o veredito foi APROVADO, persista via `im_enc(..., resolves_intent=<id>)` + `im_mw_update`. Caso contrário (sonho avulso), grave apenas se o usuário pedir. Não force persistência de plano não-aprovado.

---

## 6. Regras hard (enforcement do método)

- **Sequência, nunca simultaneidade.** Jamais misturar os papéis numa mesma resposta. Se você se pegar criticando enquanto sonha, parou de fazer Disney e voltou para a panela única.
- **Isolamento real.** Cada papel é um sub-agente que recebe só o seu insumo. O Sonhador nunca vê as críticas; o Crítico nunca vê a fantasia do Sonhador (só o Plano).
- **Crítico aponta, Realista resolve.** O Crítico que propõe a solução invadiu o papel do Realista — rejeitar.
- **Mínimo 3 rodadas, parada por `bridge_width ≥ θ` (0.85), não por opinião.** Nunca menos de 3; nunca rodada vazia só para bater meta; nunca além de 5 sem reconvocar o Sonhador. "O Crítico aprovou" sem número é parada inválida.
- **Objeção é cláusula decidível, critério é `Verify:` executável.** Predicado falsificável contra o plano, nunca prosa. Objeção sem predicado verificável é desabafo — rejeitar. Critério de sucesso sem teste observável viola o G4 do AIP — rejeitar.
- **Sentinel: nenhum número sem fonte.** Toda quantidade no PLANO é dado real ou `[estimativa]` com base declarada. Precisão fabricada é alucinação — rejeitar.
- **Multi-model amplifica, não decide.** Quando `--multi-model` ativo, a têmpera gera ataques; a parada continua sendo `bridge_width` de cláusulas. A Forja nunca substitui a métrica. Infra fora = avisa e degrada para Crítico solo, nunca bloqueia.
- **Só muda o sonho em último caso (parada D),** e só com `bridge_width` estagnado por cláusula `[FUNDAMENTAL]` — não por preguiça de iterar o plano.
- **Crítica é construtiva.** O Crítico previne problemas e garante o sucesso do plano; não é o destruidor de moral.

---

## 7. Quando NÃO usar

- Decisão trivial ou reversível de baixo custo (a sobrecarga dos 3 papéis não compensa).
- Quando o que se precisa é só validação adversarial pura → use `/red-teaming` ou `/pre-mortem`.
- Quando o problema é escolher entre opções já formadas → use `/lente-bayesiana` ou `/advocacia-do-diabo`.
- A Estratégia Disney brilha quando há **uma ideia grande e nebulosa que precisa virar plano executável e robusto** — esse é o seu lugar.
