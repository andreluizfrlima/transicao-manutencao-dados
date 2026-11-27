import os, re
from pathlib import Path
import psycopg, pytest

RAIZ = Path(__file__).resolve().parents[1]
DSN = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/manutencao")

@pytest.fixture(scope="session")
def db():
    try:
        with psycopg.connect(DSN) as conn:
            yield conn
    except psycopg.OperationalError as e:
        pytest.skip(f"Banco PostgreSQL não disponível ({e}). Configure na Semana 2.")

def consulta(nome):
    """SQL da consulta, ou None se o stub ainda só tem comentários."""
    texto = (RAIZ / "sql" / "consultas" / f"{nome}.sql").read_text(encoding="utf-8")
    sem_bloco = re.sub(r"/\*.*?\*/", "", texto, flags=re.S)
    uteis = [l for l in sem_bloco.splitlines() if l.strip() and not l.strip().startswith("--")]
    return texto if "".join(uteis).strip().strip(";") else None

def rodar(db, sql):
    cur = db.execute(sql)
    cols = [d.name for d in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]
