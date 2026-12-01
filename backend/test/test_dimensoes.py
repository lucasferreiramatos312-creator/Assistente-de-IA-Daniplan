import pytest


INVALIDOS_DIM = {

    "largura": ["", " ","INVALIDA",-10, [], {}, False],
    "altura": ["", " ", "INVALIDA",-10, [], {}, False],
    "profundidade": ["", " ", "INVALIDA",-10, [], {}, False],
    "unidade": ["", " ", "INVALIDA", -10, [], {}, False],

}

CASOS = [
    (campo, valor)
    for campo, valores in INVALIDOS_DIM.items()
    for valor in valores
]

VALIDACAO_CRUZADA = {
    "precisao_largura": ["EXATA", "APROXIMADA", "NAO_INFORMADA"],
    "precisao_altura": ["EXATA", "APROXIMADA", "NAO_INFORMADA"],
    "precisao_profundidade": ["EXATA", "APROXIMADA", "NAO_INFORMADA"]
}

CASOS_CRUZADOS = [
    (campo, valor,)
    for campo, valores in VALIDACAO_CRUZADA.items() 
    for valor in valores

]

@pytest.mark.parametrize("campo, valor", CASOS, ids=[f"{campo}={valor!r}" for campo, valor in CASOS],)
def test_dimensoes_invalidos(make_dimensoes, campo, valor):
    with pytest.raises(ValueError, match=campo):
        make_dimensoes(**{campo: valor})

@pytest.mark.parametrize("campo, valor", CASOS_CRUZADOS, ids=[f"{campo}={valor!r}" for campo, valor in CASOS_CRUZADOS],)        
def test_dimensao_validacao_cruzadas(make_dimensoes, campo, valor):
    with pytest.raises(ValueError, match=campo):
        make_dimensoes(**{campo: valor})

def test_dimensoes_validos(make_dimensoes):
    d = make_dimensoes()
    assert d.largura == 4.75
    assert d.altura == 3.12
    assert d.profundidade is None
    assert d.unidade == "M"
    assert d.precisao.precisao_largura == "EXATA"
    assert d.precisao.precisao_altura == "APROXIMADA"
    assert d.precisao.precisao_profundidade == "NAO_INFORMADA"