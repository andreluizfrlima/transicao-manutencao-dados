import pytest
from conftest import rodar

VIOLACOES = [
    ("data_falha coincide com abertura da OS",
     "SELECT count(*) FROM falhas f JOIN ordens_servico o USING (os) WHERE f.data_falha <> o.data_abertura"),
    ("toda falha pertence a OS corretiva",
     "SELECT count(*) FROM falhas f JOIN ordens_servico o USING (os) WHERE o.tipo <> 'Corretiva'"),
    ("OS não concluída não tem fechamento",
     "SELECT count(*) FROM ordens_servico WHERE status <> 'Concluida' AND data_fechamento IS NOT NULL"),
    ("horas de operação não excedem o calendário do mês",
     """SELECT count(*) FROM registro_operacao
        WHERE horas_operacao > EXTRACT(EPOCH FROM
              ((mes_referencia + INTERVAL '1 month')::timestamp - mes_referencia::timestamp))/3600"""),
]

@pytest.mark.parametrize("nome,sql", VIOLACOES, ids=[v[0] for v in VIOLACOES])
def test_sem_violacoes(db, nome, sql):
    assert rodar(db, sql)[0]["count"] == 0, nome

ARMADILHAS = [
    ("equipamento sem nenhuma falha (censura)",
     """SELECT count(*) FROM equipamentos e WHERE NOT EXISTS
        (SELECT 1 FROM ordens_servico o JOIN falhas f USING (os) WHERE o.equipamento = e.id)""", 1),
    ("OS com mais de uma falha", "SELECT count(*) FROM (SELECT os FROM falhas GROUP BY os HAVING count(*)>1) t", 1),
    ("corretiva cancelada com falha registrada",
     "SELECT count(*) FROM ordens_servico o JOIN falhas f USING (os) WHERE o.status='Cancelada'", 1),
    ("OS concluída sem custo lançado",
     "SELECT count(*) FROM ordens_servico WHERE status='Concluida' AND os NOT IN (SELECT os FROM custos)", 1),
    ("equipamento com registro de operação incompleto",
     "SELECT count(*) FROM equipamentos e WHERE (SELECT count(*) FROM registro_operacao r WHERE r.equipamento=e.id) < 3", 1),
    ("mês com zero horas de operação", "SELECT count(*) FROM registro_operacao WHERE horas_operacao = 0", 1),
]

@pytest.mark.parametrize("nome,sql,esperado", ARMADILHAS, ids=[a[0] for a in ARMADILHAS])
def test_armadilha_presente(db, nome, sql, esperado):
    """Se alguém 'limpar' o dataset, este teste avisa: o caso difícil sumiu."""
    assert rodar(db, sql)[0]["count"] == esperado, nome
