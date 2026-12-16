import pytest

from rpa_conciliacao import __version__
from rpa_conciliacao.cli import main


def test_version_mostra_nome_e_versao_e_sai_com_0(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--version"])
    assert e.value.code == 0
    assert capsys.readouterr().out.strip() == f"rpa-conciliacao {__version__}"
