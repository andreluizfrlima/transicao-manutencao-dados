import csv
from decimal import Decimal
import pytest
from conftest import RAIZ, consulta, rodar

LINHAS = list(csv.DictReader((RAIZ / "gabarito" / "indicadores.csv").open(encoding="utf-8")))

def test_gabarito_tem_tamanho_minimo():
    assert len(LINHAS) >= 18

@pytest.mark.parametrize("l", LINHAS, ids=lambda l: f"{l['consulta']}-{l['chave']}-{l['coluna']}")
def test_indicador_contra_gabarito(db, l):
    sql = consulta(l["consulta"])
    if sql is None:
        pytest.xfail("stub sem SQL: escreva a consulta na Semana 3/4")
    for campo in ("esperado", "calculado_por", "data", "memoria_calculo"):
        assert l[campo].strip(), f"gabarito sem '{campo}': calcule à mão ANTES de delegar"
    rows = rodar(db, sql)
    hits = [r for r in rows if str(list(r.values())[0]) == l["chave"]]
    assert len(hits) == 1, f"chave {l['chave']} apareceu {len(hits)}x (esperado 1)"
    assert l["coluna"] in hits[0], f"coluna {l['coluna']} ausente; contrato violado"
    obtido = hits[0][l["coluna"]]
    if obtido is None:
        assert l["esperado"].strip().upper() in {"NULL", "NULO"}, "veio NULL e o gabarito espera número"
        return
    assert l["esperado"].strip().upper() not in {"NULL", "NULO"}, "gabarito espera NULL, veio número"
    dif = abs(Decimal(str(obtido)) - Decimal(l["esperado"]))
    assert dif <= Decimal(l["tolerancia"] or "0"), f"{l['consulta']}/{l['chave']}: obtido {obtido}, esperado {l['esperado']}"

def test_custo_total_nao_duplica_por_join(db):
    """Oráculo independente do gabarito: fan-out de custos é o erro clássico."""
    sql = consulta("custos_por_equipamento")
    if sql is None:
        pytest.xfail("stub sem SQL")
    soma = sum(Decimal(str(r["custo_total"] or 0)) for r in rodar(db, sql))
    real = db.execute("SELECT SUM(mao_obra+pecas+servicos) FROM custos").fetchone()[0]
    assert abs(soma - real) <= Decimal("0.01"), "JOIN com falhas duplicou custo (OS1004 tem 2 falhas)"

def test_mtbf_de_quem_nao_falhou_nao_e_zero(db):
    sql = consulta("mtbf")
    if sql is None:
        pytest.xfail("stub sem SQL")
    v = [r for r in rodar(db, sql) if r["tag"] == "T-401"][0]["mtbf_horas"]
    assert v is None or Decimal(str(v)) > 0, "ausência de falha virou zero: dado ausente não é zero"
