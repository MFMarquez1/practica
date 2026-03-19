import sqlite3

DB = "database.db"

conn = sqlite3.connect(DB)
cur = conn.cursor()

# Tabla de usuarios
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

# Tabla de cuentas
cur.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account TEXT NOT NULL UNIQUE,
    balance REAL NOT NULL DEFAULT 0
)
""")

# Datos de ejemplo (para que funcione el demo)
cur.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES ('admin','admin123','admin')")
cur.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES ('user1','user123','user')")

cur.execute("INSERT OR IGNORE INTO accounts (account, balance) VALUES ('A1', 1000)")
cur.execute("INSERT OR IGNORE INTO accounts (account, balance) VALUES ('A2', 500)")

conn.commit()
conn.close()

print("✅ Base de datos creada: database.db (tablas: users, accounts)")