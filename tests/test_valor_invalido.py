import pytest

from rpa_conciliacao.conciliar import conciliar

PEDIDO = {"id": "P0001", "cliente": "Ana", "valor": 10.0, "data": "2026-01-01"}
LANC = {"id": 1, "descricao": "PIX Ana P0001", "valor": 10.0, "data": "2026-01-02"}


@pytest.mark.parametrize("valor", ["10", None, float("nan"), True, [10]])
def test_valor_do_pedido_que_nao_e_numero_da_erro_claro(valor):
    # antes: TypeError "unsupported operand type(s) for -: 'str' and 'float'" no meio do casamento
    with pytest.raises(ValueError, match="pedido na posição 0 com 'valor' inválido"):
        conciliar([{**PEDIDO, "valor": valor}], [LANC])


@pytest.mark.parametrize("valor", ["10", None, float("nan")])
def test_valor_do_lancamento_que_nao_e_numero_da_erro_claro(valor):
    with pytest.raises(ValueError, match="lançamento na posição 0 com 'valor' inválido"):
        conciliar([PEDIDO], [{**LANC, "valor": valor}])


def test_valor_inteiro_continua_valido():
    r = conciliar([{**PEDIDO, "valor": 10}], [LANC])
    assert r[0].status == "conciliado"
