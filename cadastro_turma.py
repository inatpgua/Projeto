import sqlite3
from tkinter import messagebox

def cadastrar_turma(nome, situacao):
    try:
        conn = sqlite3.connect("dados/ponto.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO turma (nome, situacao) VALUES (?, ?)", (nome, situacao))
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", "Turma cadastrada com sucesso.")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao cadastrar turma:\n{e}")

    def salvar():
        nome = nome_entry.get().strip()
        if not nome:
            messagebox.showerror("Erro", "O nome da turma não pode estar vazio.")
            return

        conn = sqlite3.connect("dados/ponto.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO turma (nome, situacao) VALUES (?, ?)", (nome, "Ativo"))
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", "Turma cadastrada com sucesso.")
        janela.destroy()

    tk.Button(janela, text="Salvar", command=salvar).pack(pady=10)
