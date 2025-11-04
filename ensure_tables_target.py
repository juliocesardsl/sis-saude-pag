"""
Uso: python ensure_tables_target.py <caminho_para_banco.db>
Se nenhum caminho for informado, usa './banco.db'.
O script faz backup do arquivo e cria tabelas faltantes (sem alterar tabelas existentes).
"""
import sqlite3
import shutil
import sys
from pathlib import Path
from datetime import datetime

if len(sys.argv) > 1:
    db_path = Path(sys.argv[1])
else:
    db_path = Path.cwd() / 'banco.db'

if not db_path.exists():
    print(f"Arquivo de banco não encontrado: {db_path}")
    sys.exit(1)

# backup
bak = db_path.with_suffix('.db.backup_' + datetime.now().strftime('%Y%m%d_%H%M%S'))
shutil.copy2(db_path, bak)
print(f"Backup criado: {bak}")

conn = sqlite3.connect(db_path)
cur = conn.cursor()

def ensure_table(name, create_sql, alter_checks=None):
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (name,))
    if not cur.fetchone():
        print(f"Criando tabela '{name}'...")
        cur.execute(create_sql)
        conn.commit()
        print(f"Tabela '{name}' criada.")
    else:
        if alter_checks:
            cur.execute(f"PRAGMA table_info({name})")
            cols = {r[1] for r in cur.fetchall()}
            for col, sql in alter_checks.items():
                if col not in cols:
                    print(f"Adicionando coluna '{col}' em {name}...")
                    cur.execute(sql)
                    conn.commit()
                    print(f"Coluna '{col}' adicionada em {name}.")

# Schemas razoáveis com base no código
ensure_table('users', '''
    CREATE TABLE IF NOT EXISTS users (
        id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
        nome_usuario TEXT UNIQUE,
        senha TEXT,
        status TEXT DEFAULT 'ATIVO',
        nome_completo TEXT,
        num_matr TEXT,
        perfil TEXT
    )
''')

ensure_table('indice', '''
    CREATE TABLE IF NOT EXISTS indice (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo_indice TEXT,
        valor REAL,
        data_vigencia TEXT,
        data_atualizacao TEXT,
        usuario_id INTEGER,
        status TEXT DEFAULT 'ATIVO'
    )
''')

ensure_table('pagamentos', '''
    CREATE TABLE IF NOT EXISTS pagamentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        valor REAL,
        data_inicial TEXT,
        data_final TEXT,
        percentual_concedido REAL,
        salario_13 INTEGER,
        um_terco_ferias INTEGER,
        observacoes TEXT,
        beneficiario_id INTEGER,
        indice_vinculado TEXT,
        data_atualizacao DATETIME,
        usuario_id INTEGER,
        status TEXT DEFAULT 'ATIVO'
    )
''', alter_checks={
    'data_atualizacao': "ALTER TABLE pagamentos ADD COLUMN data_atualizacao DATETIME",
    'usuario_id': "ALTER TABLE pagamentos ADD COLUMN usuario_id INTEGER",
    'status': "ALTER TABLE pagamentos ADD COLUMN status TEXT DEFAULT 'ATIVO'"
})

ensure_table('pagamento_gerados', '''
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

ensure_table('beneficiarios', '''
    CREATE TABLE IF NOT EXISTS beneficiarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome_completo TEXT,
        cpf TEXT,
        rg TEXT,
        data_nascimento TEXT,
        endereco TEXT,
        identidade TEXT,
        orgao_emissor TEXT,
        naturalidade TEXT
    )
''', alter_checks={
    'identidade': "ALTER TABLE beneficiarios ADD COLUMN identidade TEXT",
    'orgao_emissor': "ALTER TABLE beneficiarios ADD COLUMN orgao_emissor TEXT",
    'naturalidade': "ALTER TABLE beneficiarios ADD COLUMN naturalidade TEXT"
})

ensure_table('representantes_legais', '''
    CREATE TABLE IF NOT EXISTS representantes_legais (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        cpf TEXT,
        telefone TEXT,
        email TEXT,
        digitoconta TEXT,
        cpf_beneficiario TEXT
    )
''', alter_checks={
    'email': "ALTER TABLE representantes_legais ADD COLUMN email TEXT",
    'digitoconta': "ALTER TABLE representantes_legais ADD COLUMN digitoconta TEXT",
    'cpf_beneficiario': "ALTER TABLE representantes_legais ADD COLUMN cpf_beneficiario TEXT"
})

print('Verificando existência de tabelas concluída.')
conn.close()
print('Pronto.')
