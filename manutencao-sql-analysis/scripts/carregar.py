import os
from pathlib import Path
import psycopg

RAIZ = Path(__file__).resolve().parents[1]
DSN = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/manutencao")
TABELAS = ["equipamentos", "ordens_servico", "falhas", "custos", "registro_operacao"]

if not any(h in DSN for h in ("localhost", "127.0.0.1")) and os.environ.get("PERMITIR_BANCO_REMOTO") != "1":
    raise SystemExit("Recusado: banco não-local. Este script só carrega base de teste.")

with psycopg.connect(DSN, autocommit=True) as conn:
    conn.execute("SET client_encoding TO 'UTF8'")
    conn.execute((RAIZ / "sql" / "schema.sql").read_text(encoding="utf-8"))
    conn.execute("TRUNCATE " + ", ".join(TABELAS) + " CASCADE")
    for t in TABELAS:
        with conn.cursor() as cur, cur.copy(f"COPY {t} FROM STDIN (FORMAT csv, HEADER true)") as cp:
            cp.write((RAIZ / "dados" / "processados" / f"{t}.csv").read_bytes())
print("carga ok")
