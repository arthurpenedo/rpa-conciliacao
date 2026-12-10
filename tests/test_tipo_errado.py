import pytest

from rpa_conciliacao.conciliar import conciliar, precisao, resumo

PEDIDO = {"id": "P0001", "cliente": "Ana Souza", "valor": 45.0, "data": "2026-10-02"}
LANCAMENTO = {"id": "L1", "descricao": "PIX P0001", "valor": 45.0, "data": "2026-10-03"}


@pytest.mark.parametrize("pedidos", [None, "abc", {"id": "P1"}, 5])
def test_pedidos_que_nao_e_lista_levanta_typeerror_claro(pedidos):
    # antes: None dava "'NoneType' object is not iterable" e uma str dava ValueError sobre a letra 'a'
    with pytest.raises(TypeError, match="pedidos precisa ser uma lista de dicts"):
        conciliar(pedidos, [LANCAMENTO])


def test_extrato_que_nao_e_lista_levanta_typeerror_claro():
    with pytest.raises(TypeError, match="extrato precisa ser uma lista de dicts"):
        conciliar([PEDIDO], None)


def test_resumo_com_pedido_sem_id_ou_lista_errada_da_erro_claro():
    # antes: KeyError 'id' / "'NoneType' object is not iterable"
    with pytest.raises(ValueError, match="pedido na posição 0 sem a chave 'id'"):
        resumo([], [{"valor": 1.0}])
    with pytest.raises(TypeError, match="pedidos precisa ser uma lista de dicts"):
        resumo([], None)
    assert resumo(conciliar([PEDIDO], [LANCAMENTO]), [PEDIDO])["conciliado"] == 1


def test_precisao_com_gabarito_que_nao_e_dict_levanta_typeerror_claro():
    # antes: AttributeError "'NoneType' object has no attribute 'items'"
    for ruim in (None, ["L1"]):
        with pytest.raises(TypeError, match="gabarito precisa ser um dict"):
            precisao([], ruim)
    assert precisao(conciliar([PEDIDO], [LANCAMENTO]), {"L1": "P0001"})["precisao"] == 1.0


def test_item_que_nao_e_dict_diz_a_posicao():
    # antes: "argument of type 'int' is not iterable"
    with pytest.raises(TypeError, match="pedido na posição 1 precisa ser um dict, não int"):
        conciliar([PEDIDO, 1], [LANCAMENTO])
