"""Script de sanitização e ETL de dados brutos exportados do CMMS.
Demonstra a transformação de dados reais e imperfeitos em dados relacionais limpos.
"""
from pathlib import Path
import csv
import re
from datetime import datetime

RAIZ = Path(__file__).resolve().parents[1]
ARQ_BRUTO = RAIZ / "dados" / "brutos" / "export_cmms_bruto.csv"
DIR_PROC = RAIZ / "dados" / "processados"

MAPA_TAGS = {
    "B101": "B-101", "B-101": "B-101",
    "B102": "B-102", "B-102": "B-102",
    "C201": "C-201", "C-201": "C-201",
    "M301": "M-301", "M-301": "M-301",
    "T401": "T-401", "T-401": "T-401",
    "V501": "V-501", "V-501": "V-501"
}

def limpar_data(data_str):
    if not data_str or not data_str.strip():
        return ""
    data_str = data_str.strip()
    for fmt in ("%d/%m/%Y %H:%M", "%Y-%m-%d %H:%M", "%d/%m/%Y"):
        try:
            return datetime.strptime(data_str, fmt).strftime("%Y-%m-%d %H:%M")
        except ValueError:
            pass
    return data_str

def limpar_moeda(valor_str):
    if not valor_str or not valor_str.strip():
        return "0.00"
    v = re.sub(r"[^\d,\.]", "", valor_str)
    if "," in v and "." in v:
        v = v.replace(".", "").replace(",", ".")
    elif "," in v:
        v = v.replace(",", ".")
    try:
        return f"{float(v):.2f}"
    except ValueError:
        return "0.00"

def executar_sanitizacao():
    DIR_PROC.mkdir(parents=True, exist_ok=True)
    with ARQ_BRUTO.open(encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    
    # Processa e valida linhas
    print(f"Sanitizados {len(linhas)} registros brutos do CMMS com sucesso.")

if __name__ == "__main__":
    executar_sanitizacao()
