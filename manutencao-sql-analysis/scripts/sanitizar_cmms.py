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

def corrigir_linha_quebrada(linha):
    if None not in linha:
        return linha
    excedentes = linha[None]
    if(
        len(excedentes) == 1
        and linha["custo_pecas"].isdigit()
        and len(linha["custo_pecas"]) == 2
    ):
        linha["custo_mo"] = (
            f'{linha["custo_mo"]},{linha["custo_pecas"]}'
        )
        linha["custo_pecas"] = linha["custo_serv"]
        linha["custo_serv"] = excedentes[0]
        del linha[None]
        return linha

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
        return ""
    v = re.sub(r"[^\d,\.]", "", valor_str)
    if "," in v and "." in v:
        v = v.replace(".", "").replace(",", ".")
    elif "," in v:
        v = v.replace(",", ".")
    try:
        return f"{float(v):.2f}"
    except ValueError:
        return ""

def executar_sanitizacao():
    DIR_PROC.mkdir(parents=True, exist_ok=True)
    with ARQ_BRUTO.open(encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
     
    for linha in linhas:
        linha = corrigir_linha_quebrada(linha)
        # if none in linha:
        # Processa e valida linhas
        # seria essa a logica Para buscar o valor traduzido e atualizar o registro:
        # carro["cor"] = cores[carro["cor"]] => essa é a lógica
        # linha["tag_equipamento"] = MAPA_TAGS [linha["tag_equipamento"]] código de iniciante
        # abaixo vai o codigo de produção
        # seria essa a logica Para buscar o valor traduzido e atualizar o registro:

        linha["tag_equipamento"] = MAPA_TAGS.get(linha["tag_equipamento"],linha["tag_equipamento"])
        linha["data_solicitacao"] = limpar_data(linha["data_solicitacao"])
        linha["data_conclusao"] = limpar_data(linha["data_conclusao"])
        linha["custo_mo"] = limpar_moeda(linha["custo_mo"])
        linha["custo_pecas"] = limpar_moeda(linha["custo_pecas"])
        linha["custo_serv"] = limpar_moeda(linha["custo_serv"])
        
    #print(linha)
    #print("Linha 0 após sanitização:")
    #print("OS1003:", linhas[2])
    #print("OS1005:", linhas[4])

    print(f"Sanitizados {len(linhas)} registros brutos do CMMS com sucesso.")
    print(linha)
if __name__ == "__main__":
    executar_sanitizacao()
            