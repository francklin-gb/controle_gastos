import sqlite3
from contextlib import contextmanager

CAMINHO = 'gastos.db'

@contextmanager
def conectar():
    con = sqlite3.connect(CAMINHO)
    try:
        with con:
            cursor = con.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS gastos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                valor_centavos INTEGER NOT NULL CHECK (valor_centavos >= 0),
                categoria TEXT NOT NULL,
                data TEXT NOT NULL
            )''')
            yield con
    finally:
        con.close()

def adicionar (valor_centavos, categoria, data):
    with conectar() as con:
        con.execute(
            "INSERT INTO gastos (valor_centavos, categoria, data) VALUES (?, ?, ?)",
            (valor_centavos, categoria, data)
        )

def listar():
    with conectar() as con:
        cursor = con.execute(
    "SELECT id, valor_centavos, categoria, data FROM gastos ORDER BY data, id"
)
        return cursor.fetchall()

def apagar(gasto_id):
    with conectar() as con:
        cursor = con.execute("DELETE FROM gastos WHERE id =?", (gasto_id,)) 
        return cursor.rowcount

def apagar_todos():
    with conectar() as con:
        cursor = con.execute("DELETE FROM gastos")
        con.execute("DELETE FROM sqlite_sequence WHERE name = 'gastos'")
        return cursor.rowcount

def total_por_categoria(mes):
   with conectar() as con:
        cursor = con.execute(
            """
            SELECT categoria, SUM(valor_centavos)
            FROM gastos
            WHERE data LIKE ?
            GROUP BY categoria
            ORDER BY categoria
            """,
            (f"{mes}%",),
        )
        return cursor.fetchall()