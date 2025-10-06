import sqlite3
import hashlib
import os

def criar_banco():
    os.makedirs("dados", exist_ok=True)
    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()

    # Tabela empresa
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS empresa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cnpj TEXT NOT NULL,
            situacao TEXT NOT NULL
        )
    """)

    # Tabela turma
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS turma (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            horario_entrada TEXT,
            horario_saida TEXT,
            situacao TEXT NOT NULL
        )
    """)

    # Tabela aprendiz
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS aprendiz (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT NOT NULL,
            codigo TEXT NOT NULL UNIQUE,
            turma_id INTEGER,
            empresa_id INTEGER,
            situacao TEXT NOT NULL,
            FOREIGN KEY (empresa_id) REFERENCES empresa(id),
            FOREIGN KEY (turma_id) REFERENCES turma(id)
        )
    """)

    # Tabela registro
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registro (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL,
            data TEXT NOT NULL,
            hora TEXT NOT NULL,
            tipo TEXT NOT NULL,
            justificativa TEXT
        )
    """)

    # Tabela usuarios
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL,
            tipo TEXT NOT NULL
        )
    """)

    # Usuário admin padrão
    cursor.execute("SELECT COUNT(*) FROM usuarios WHERE usuario = 'admin'")
    if cursor.fetchone()[0] == 0:
        senha_padrao = hashlib.sha256("admin".encode()).hexdigest()
        cursor.execute("INSERT INTO usuarios (usuario, senha_hash, tipo) VALUES (?, ?, ?)",
                       ("admin", senha_padrao, "ADM"))

    conn.commit()
    conn.close()
    print("Banco de dados criado com sucesso.")

if __name__ == "__main__":
    criar_banco()