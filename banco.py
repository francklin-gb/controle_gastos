import sqlite3

def conectar():
    con = sqlite3.connect('gastos.db')
    cursor = con.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        valor_centavos INTEGER NOT NULL CHECK (valor_centavos >= 0),
        categoria TEXT NOT NULL,
        data TEXT NOT NULL
    )''')
    return con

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