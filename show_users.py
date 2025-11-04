import sqlite3
from pathlib import Path
p = Path(r"f:/SEGEA/RECENTES/SUGEP/COPAG/DICOP/Julio/SisSES/banco.db")
print("DB:", p)
if not p.exists():
    print("Arquivo banco.db não encontrado em:", p)
    raise SystemExit(1)
conn = sqlite3.connect(p)
c = conn.cursor()
try:
    c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    if not c.fetchone():
        print("Tabela 'users' não existe neste banco.")
    else:
        print('\nEsquema da tabela users:')
        c.execute("PRAGMA table_info(users)")
        for col in c.fetchall():
            print(col)
        print('\nConteúdo da tabela users:')
        c.execute("SELECT * FROM users")
        rows = c.fetchall()
        if not rows:
            print('Nenhum registro em users (tabela vazia).')
        else:
            for r in rows:
                print(r)
except Exception as e:
    print('Erro ao consultar banco:', e)
finally:
    conn.close()
