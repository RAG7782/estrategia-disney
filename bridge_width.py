#!/usr/bin/env python3
"""Medidor determinístico de bridge_width para a Estratégia Disney.

Núcleo testável SEM LLM (padrão "agente na borda, determinismo no núcleo" do
Codex-Driver): o agente gera as cláusulas nos papéis; este módulo só CONTA e
DECIDE a parada — de forma reprodutível e auditável.

bridge_width = cláusulas_bloqueantes_resolvidas / cláusulas_bloqueantes_totais

Uso:
    python3 bridge_width.py rodadas.json
    python3 bridge_width.py --selftest

Formato de rodadas.json: lista de rodadas, cada uma com as cláusulas bloqueantes
e seu estado (resolved True/False) ao FIM da revisão do Realista daquela rodada.
"""
from __future__ import annotations
import json
import sys
from dataclasses import dataclass

THETA = 0.85       # limiar de convergência (faixa da prova EC-103 = 0.88)
MIN_ROUNDS = 3     # piso: rodada 3 confirma estabilidade
MAX_ROUNDS = 5     # teto de segurança


@dataclass
class Verdict:
    bridge_width: float
    round_index: int
    decision: str      # APROVADO | APROVADO_COM_RESSALVAS | CONTINUA | SONHO_A_REVISAR
    resolved: int
    total: int
    stagnant_rounds: int


def compute_bridge_width(blocking_clauses: list[dict]) -> tuple[int, int, float]:
    """Conta resolvidas/totais. Cláusula = {"text": str, "resolved": bool, "fundamental": bool}.

    >>> compute_bridge_width([{"resolved": True}, {"resolved": False}])
    (1, 2, 0.5)
    >>> compute_bridge_width([])
    (0, 0, 1.0)
    """
    total = len(blocking_clauses)
    if total == 0:
        return 0, 0, 1.0  # sem bloqueantes = convergido por vacuidade
    resolved = sum(1 for c in blocking_clauses if c.get("resolved"))
    return resolved, total, round(resolved / total, 4)


def decide(rounds: list[dict]) -> Verdict:
    """Aplica as regras de parada A/B/C/D sobre a sequência de rodadas.

    Cada rodada: {"blocking_clauses": [...]}. A decisão usa a última rodada,
    com piso MIN_ROUNDS e teto MAX_ROUNDS, e detecta estagnação por fundamental.
    """
    if not rounds:
        raise ValueError(f"rounds vazio — esperado >=1 rodada, recebido {rounds!r}")

    widths: list[float] = []
    for r in rounds:
        _, _, w = compute_bridge_width(r.get("blocking_clauses", []))
        widths.append(w)

    n = len(rounds)
    last = rounds[-1]
    resolved, total, width = compute_bridge_width(last.get("blocking_clauses", []))

    has_fundamental = any(
        c.get("fundamental") and not c.get("resolved")
        for c in last.get("blocking_clauses", [])
    )
    # estagnação: width não sobe por 2 rodadas consecutivas
    stagnant = 0
    for i in range(len(widths) - 1, 0, -1):
        if widths[i] <= widths[i - 1]:
            stagnant += 1
        else:
            break

    # regra D — sonho inviável (tem prioridade: problema é a visão)
    if has_fundamental and stagnant >= 2 and n >= MIN_ROUNDS:
        decision = "SONHO_A_REVISAR"
    # regra C — teto
    elif n >= MAX_ROUNDS:
        decision = "APROVADO" if width >= THETA else "APROVADO_COM_RESSALVAS"
    # regra A — convergência (só a partir do piso B)
    elif n >= MIN_ROUNDS and width >= THETA:
        decision = "APROVADO"
    else:
        decision = "CONTINUA"

    return Verdict(width, n, decision, resolved, total, stagnant)


def _selftest() -> int:
    import doctest
    fails, _ = doctest.testmod(verbose=False)
    cases = [
        # (rounds, expected_decision, expected_width_final)
        ([{"blocking_clauses": [{"resolved": True}, {"resolved": False}]}] * 2,
         "CONTINUA", 0.5),  # n<3 nunca aprova
        ([{"blocking_clauses": [{"resolved": True}] * 9 + [{"resolved": False}]}] * 3,
         "APROVADO", 0.9),  # n=3, width 0.9 >= 0.85
        ([{"blocking_clauses": [{"resolved": False}, {"resolved": False, "fundamental": True}]}] * 3,
         "SONHO_A_REVISAR", 0.0),  # estagnado + fundamental
        ([{"blocking_clauses": [{"resolved": True}, {"resolved": False}]}] * 5,
         "APROVADO_COM_RESSALVAS", 0.5),  # teto sem convergir
    ]
    ok = 0
    for i, (rounds, exp_dec, exp_w) in enumerate(cases):
        v = decide(rounds)
        passed = v.decision == exp_dec and abs(v.bridge_width - exp_w) < 1e-6
        ok += passed
        mark = "✅" if passed else "❌"
        print(f"  {mark} caso {i}: decision={v.decision} (esp {exp_dec}), "
              f"bw={v.bridge_width} (esp {exp_w})")
    total = len(cases)
    print(f"\nselftest: {ok}/{total} casos + doctests {'OK' if fails == 0 else f'{fails} FALHAS'}")
    return 0 if (ok == total and fails == 0) else 1


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return _selftest()
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = argv[1]
    try:
        with open(path, encoding="utf-8") as f:
            rounds = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"erro lendo {path!r}: {e}", file=sys.stderr)
        return 1
    v = decide(rounds)
    print(json.dumps({
        "bridge_width": v.bridge_width,
        "round": v.round_index,
        "decision": v.decision,
        "resolved": v.resolved,
        "total": v.total,
        "stagnant_rounds": v.stagnant_rounds,
        "theta": THETA,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
