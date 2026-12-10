import pytest

from rpa_conciliacao.conciliar import conciliar

LANC = {"id": 1, "descricao": "PIX Ana P0001", "valor": 10.0, "data": "2026-01-02"}


def test_pedidos_com_o_mesmo_id_levantam_erro_em_vez_de_sumir_um():
    # antes: o segundo P0001 sobrescrevia o primeiro e a conciliação seguia sem avisar
    pedidos = [
        {"id": "P0001", "cliente": "Ana", "valor": 10.0, "data": "2026-01-01"},
        {"id": "P0001", "cliente": "Bia", "valor": 99.0, "data": "2026-01-01"},
    ]
    with pytest.raises(ValueError, match="pedidos com id repetido: P0001"):
        conciliar(pedidos, [LANC])


def test_ids_diferentes_continuam_funcionando():
    pedidos = [
        {"id": "P0001", "cliente": "Ana", "valor": 10.0, "data": "2026-01-01"},
        {"id": "P0002", "cliente": "Bia", "valor": 99.0, "data": "2026-01-01"},
    ]
    assert conciliar(pedidos, [LANC])[0].pedido_id == "P0001"
