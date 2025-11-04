import sqlite3
from pathlib import Path
from datetime import datetime
import shutil

DB_PATH = Path(r"f:/SEGEA/RECENTES/SUGEP/COPAG/DICOP/Julio/SisSES/banco.db")

if not DB_PATH.exists():
    print(f"Arquivo de banco não encontrado: {DB_PATH}")
    raise SystemExit(1)

# backup
bak = DB_PATH.with_suffix('.db.backup_' + datetime.now().strftime('%Y%m%d_%H%M%S'))
shutil.copy2(DB_PATH, bak)
print(f"Backup criado: {bak}")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Garantir tabela pagamento_gerados
cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='pagamento_gerados'")
if not cur.fetchone():
    print("Tabela 'pagamento_gerados' inexistente — criando...")
    cur.execute('''
        CREATE TABLE IF NOT EXISTS pagamento_gerados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parametro_id INTEGER,
            valor REAL,
            percentual_usado REAL,
            valor_indice REAL,
            data_geracao TEXT,
            data_de_pagamento TEXT,
            observacoes TEXT,
            beneficiario_id INTEGER,
            cpf_beneficiario TEXT
        )
    ''')
    conn.commit()
    print("Tabela 'pagamento_gerados' criada com sucesso.")
else:
    print("Tabela 'pagamento_gerados' já existe. Nenhuma ação necessária.")

conn.close()
print("Concluído.")
