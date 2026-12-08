from rpa_conciliacao.conciliar import normalizar


def test_normalizar_none_vira_texto_vazio():
    assert normalizar(None) == ""


def test_normalizar_continua_tirando_acento_e_espaco():
    assert normalizar("  João   da Silva ") == "JOAO DA SILVA"
