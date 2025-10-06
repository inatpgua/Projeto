import sqlite3
import hashlib

def criar_admin():
    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()

    # Verifica se o usuário 'admin' já existe
    cursor.execute("SELECT COUNT(*) FROM usuarios WHERE usuario = 'admin'")
    existe = cursor.fetchone()[0]

    if existe == 0:
        senha_hash = hashlib.sha256("admin".encode()).hexdigest()
        cursor.execute("INSERT INTO usuarios (usuario, senha_hash, tipo) VALUES (?, ?, ?)",
                       ("admin", senha_hash, "ADM"))
        conn.commit()
        print("Usuário administrador criado com sucesso.")
    else:
        print("Usuário administrador já existe.")

    conn.close()

if __name__ == "__main__":
    criar_admin()
