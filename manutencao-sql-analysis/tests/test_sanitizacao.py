import csv
import re
from pathlib import Path
import pytest

RAIZ = Path(__file__).resolve().parents[1]

def test_dados_processados_existem():
    for tab in ["equipamentos", "ordens_servico", "falhas", "custos", "registro_operacao"]:
        arq = RAIZ / "dados" / "processados" / f"{tab}.csv"
        assert arq.exists(), f"Arquivo processado {tab}.csv não foi gerado."

def test_tags_padronizadas():
    arq = RAIZ / "dados" / "processados" / "equipamentos.csv"
    with arq.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            assert re.match(r"^[A-Z]-\d{3}$", row["tag"]), f"Tag fora do padrão: {row['tag']}"

def test_datas_ordens_servico_formato_iso():
    arq = RAIZ / "dados" / "processados" / "ordens_servico.csv"
    padrao = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$"
    with arq.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            assert re.match(padrao, row["data_abertura"]), f"Data abertura inválida: {row['data_abertura']}"
            if row["data_fechamento"]:
                assert re.match(padrao, row["data_fechamento"]), f"Data fechamento inválida: {row['data_fechamento']}"
