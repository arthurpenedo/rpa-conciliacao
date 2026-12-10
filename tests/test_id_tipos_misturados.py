import pytest

from rpa_conciliacao.conciliar import conciliar

PEDIDO = {"id": "P0001", "cliente": "Ana Souza", "valor": 45.0, "data": "2026-10-02"}
LANCAMENTO = {"id": "L1", "descricao": "PIX P0001", "valor": 45.0, "data": "2026-10-03"}


def test_lancamentos_com_id_int_e_str_dao_erro_claro():
    outro = {**LANCAMENTO, "id": 2}
    with pytest.raises(ValueError, match="lançamento na posição 1 com id do tipo int"):
        conciliar([PEDIDO], [LANCAMENTO, outro])


def test_pedidos_com_id_int_e_str_dao_erro_claro():
    outro = {**PEDIDO, "id": 7}
    with pytest.raises(ValueError, match="pedido na posição 1 com id do tipo int"):
        conciliar([PEDIDO, outro], [LANCAMENTO])


def test_ids_inteiros_em_todos_continuam_funcionando():
    lan = {**LANCAMENTO, "id": 1}
    ped = {**PEDIDO, "id": 1}
    assert len(conciliar([ped], [lan])) == 1
