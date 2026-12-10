import pytest

from rpa_conciliacao.conciliar import conciliar

PEDIDO = {"id": "P0001", "cliente": "Ana", "valor": 10.0, "data": "2026-01-01"}
LANC = {"id": 1, "descricao": "PIX Ana P0001", "valor": 10.0, "data": "2026-01-02"}


@pytest.mark.parametrize("data", ["02/01/2026", "ontem", None, 20260101])
def test_data_do_lancamento_fora_de_aaaa_mm_dd_da_erro_claro(data):
    # antes: "02/01/2026" passava em silêncio quando o código do pedido batia, e "ontem" dava
    # "Invalid isoformat string" sem dizer qual linha
    with pytest.raises(ValueError, match="lançamento na posição 0 com 'data' inválida"):
        conciliar([PEDIDO], [{**LANC, "data": data}])


@pytest.mark.parametrize("data", ["ontem", None])
def test_data_do_pedido_invalida_da_erro_claro(data):
    with pytest.raises(ValueError, match="pedido na posição 0 com 'data' inválida"):
        conciliar([{**PEDIDO, "data": data}], [LANC])
