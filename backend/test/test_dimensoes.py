import pytest


INVALIDOS_DIM = {

    "largura": ["", " ","INVALIDA",-10, [], {}],
    "altura": ["", " ", "INVALIDA",-10, [], {}],
    "profundidade": ["", " ", "INVALIDA",-10, [], {}],
    "unidade": ["", " ", "INVALIDA", -10, [], {}],

}

CASOS = [
    (campo, valor)
    for campo, valores in INVALIDOS_DIM.items()
    for valor in valores
]

CAMPOS = ["largura", "altura", "profundidade"]

CRUZADA_INVALIDO = [
    (4.5, "NAO_INFORMADA"),
    (None, "EXATA"),
    (None, "APROXIMADA"),
    (4.25, "NAO_INTERPRETADO")    
]

@pytest.mark.parametrize("campo, valor", CASOS, ids=[f"{campo}={valor!r}" for campo, valor in CASOS],)
def test_dimensoes_invalidos(make_dimensoes, campo, valor):
    with pytest.raises(ValueError, match=campo):
        make_dimensoes(**{campo: valor})

@pytest.mark.parametrize("campo", CAMPOS)
@pytest.mark.parametrize("medida, precisao", CRUZADA_INVALIDO, ids=[f"medida={m}-precisao={p}" for m, p in CRUZADA_INVALIDO],)
def test_dimensao_validacao_cruzadas(make_dimensoes, campo, medida, precisao):
    with pytest.raises(ValueError, match=campo):
        make_dimensoes(**{campo: medida}, precisao_overrides={f"precisao_{campo}": precisao},)

def test_dimensoes_validos(make_dimensoes):
    d = make_dimensoes()
    assert d.largura == 4.75
    assert d.altura == 3.12
    assert d.profundidade is None
    assert d.unidade == "M"
    assert d.precisao.precisao_largura == "EXATA"
    assert d.precisao.precisao_altura == "APROXIMADA"
    assert d.precisao.precisao_profundidade == "NAO_INFORMADA"