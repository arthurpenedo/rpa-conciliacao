import pytest

from rpa_conciliacao.conciliar import conciliar

PEDIDO = {"id": "P0001", "cliente": "Ana Souza", "valor": 45.0, "data": "2026-10-02"}
LANCAMENTO = {"id": "L1", "descricao": "PIX P0001", "valor": 45.0, "data": "2026-10-03"}


def test_pedido_sem_id_da_erro_claro():
    sem_id = {k: v for k, v in PEDIDO.items() if k != "id"}
    with pytest.raises(ValueError, match="pedido na posição 0 sem a chave 'id'"):
        conciliar([sem_id], [LANCAMENTO])


def test_lancamento_sem_id_da_erro_claro():
    sem_id = {k: v for k, v in LANCAMENTO.items() if k != "id"}
    with pytest.raises(ValueError, match="lançamento na posição 0 sem a chave 'id'"):
        conciliar([PEDIDO], [sem_id])


def test_entradas_completas_continuam_conciliando():
    assert conciliar([PEDIDO], [LANCAMENTO])[0].status == "conciliado"
