# -*- coding: utf-8 -*-
"""Fronteira hostil: nenhuma entrada deve produzir excecao crua.

Excecao controlada e recusa declarada. Excecao crua e AttributeError,
IndexError, ZeroDivisionError e afins: significa que o motor quebrou antes
de decidir, e o chamador recebe traceback em vez de veredito.
"""
import os, sys, pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import decision_receipt as motor

CONTROLADAS = (ValueError, TypeError, KeyError, ArithmeticError)
FUNCOES = ("canonical", "sha3_seal", "declared_rule", "trivalent", "emit")
CASOS = [None, {}, {"payload": None}, {"payload": "x", "seal": 123},
         [], "texto", 0, b"\x00\xff", {"a": {"b": [None]}}]


@pytest.mark.parametrize("nome", FUNCOES)
def test_nenhuma_excecao_crua(nome):
    fn = getattr(motor, nome)
    cruas = []
    for caso in CASOS:
        try:
            fn(caso)
        except CONTROLADAS:
            pass
        except Exception as e:  # noqa: BLE001 - e exatamente o que se quer detectar
            cruas.append(f"{nome}({type(caso).__name__}) -> {type(e).__name__}")
    assert cruas == [], "excecao crua na fronteira: " + "; ".join(cruas)


def test_recusa_tem_tipo_declarado():
    """Entrada impossivel deve virar recusa, nao resultado silencioso."""
    with pytest.raises(CONTROLADAS):
        motor.trivalent({"metric": "nao-numero", "shots": "muitos"})
