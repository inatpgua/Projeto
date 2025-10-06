import tkinter as tk
from tkinter import messagebox
import sqlite3
from interface import abrir_interface_principal
import os, sys

def autenticar():
    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

    try:
        import hashlib
        # Detecta caminho correto do banco, mesmo em exe
        # Sempre busca o banco na pasta do executável/script
        base_path = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(sys.argv[0]))
        db_path = os.path.join(base_path, 'dados', 'ponto.db')
        messagebox.showinfo("Diagnóstico", f"Caminho do banco: {db_path}")

        conexao = sqlite3.connect(db_path)
        cursor = conexao.cursor()
        senha_hash = hashlib.sha256(senha.encode()).hexdigest()
        cursor.execute("SELECT tipo FROM usuarios WHERE usuario=? AND senha_hash=?", (usuario, senha_hash))
        resultado = cursor.fetchone()
        conexao.close()

        if resultado:
            tipo = resultado[0]
            janela_login.destroy()
            try:
                abrir_interface_principal(tipo, usuario)
            except Exception as e:
                messagebox.showerror("Erro", f"Falha ao abrir a interface principal:\n{e}")
        else:
            # Diagnóstico detalhado
            conexao = sqlite3.connect(db_path)
            cursor = conexao.cursor()
            cursor.execute("SELECT usuario FROM usuarios")
            usuarios = cursor.fetchall()
            conexao.close()
            msg = f"Usuário ou senha inválidos. Usuários cadastrados: {[u[0] for u in usuarios]}\nSenha digitada (hash): {senha_hash}"
            messagebox.showerror("Erro", msg)
    except Exception as e:
        messagebox.showerror("Erro", f"Erro na autenticação:\n{e}")

# Interface de login
janela_login = tk.Tk()
janela_login.title("Login - Controle de Ponto INAT")
janela_login.geometry("300x180")

tk.Label(janela_login, text="Usuário:").pack(pady=5)
entrada_usuario = tk.Entry(janela_login)
entrada_usuario.pack()

tk.Label(janela_login, text="Senha:").pack(pady=5)
entrada_senha = tk.Entry(janela_login, show="*")
entrada_senha.pack()

tk.Button(janela_login, text="Entrar", command=autenticar).pack(pady=15)

janela_login.mainloop()
