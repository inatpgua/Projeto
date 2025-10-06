import tkinter as tk
from tkinter import messagebox
import datetime
import sqlite3
import pandas as pd
from fpdf import FPDF

from modulos.cadastro_empresa import cadastrar_empresa
from modulos.cadastro_turma import cadastrar_turma
from modulos.cadastro_aprendiz import cadastrar_aprendiz
from modulos.cadastro_registro import cadastrar_registro
from modulos.edicao_empresa import editar_empresa
from modulos.edicao_turma import editar_turma
from modulos.edicao_aprendiz import editar_aprendiz
from modulos.edicao_registro import editar_registro
from modulos.consultas_empresa import consultar_empresas
from modulos.consultas_turma import consultar_turmas
from modulos.consultas_aprendiz import consultar_aprendizes
from modulos.consultas_registro import consultar_registros

def exportar_excel(resultados, nome_arquivo="relatorio.xlsx"):
    colunas = ["Nome", "Data", "Hora", "Tipo"]
    df = pd.DataFrame(resultados, columns=colunas)
    df.to_excel(nome_arquivo, index=False)
    messagebox.showinfo("Exportado", f"Relatório salvo como {nome_arquivo}")

def exportar_pdf(resultados, nome_arquivo="relatorio.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Relatório de Ponto", ln=True, align="C")
    pdf.ln(10)
    for linha in resultados:
        texto = f"{linha[0]} | {linha[1]} | {linha[2]} | {linha[3]}"
        pdf.cell(200, 10, txt=texto, ln=True)
    pdf.output(nome_arquivo)
    messagebox.showinfo("Exportado", f"Relatório salvo como {nome_arquivo}")
def abrir_menu(titulo, cadastro_func, consulta_func, edicao_func, campos_cadastro, campos_edicao):
    menu = tk.Toplevel()
    menu.title(titulo)

    def abrir_cadastro():
        janela = tk.Toplevel()
        janela.title(f"Cadastrar {titulo}")
        entradas = []
        for i, campo in enumerate(campos_cadastro):
            tk.Label(janela, text=campo).grid(row=i, column=0)
            if campo.startswith("Situação"):
                var = tk.StringVar(janela)
                opcoes = ["Ativo", "Inativo"] if titulo != "Aprendiz" else ["Ativo", "Rescindido", "Concluído"]
                var.set(opcoes[0])
                menu_opcao = tk.OptionMenu(janela, var, *opcoes)
                menu_opcao.grid(row=i, column=1)
                entradas.append(var)
            else:
                entrada = tk.Entry(janela)
                entrada.grid(row=i, column=1)
                entradas.append(entrada)

        def salvar():
            valores = [e.get() for e in entradas]
            cadastro_func(*valores)
            messagebox.showinfo("Sucesso", f"{titulo} cadastrado.")
            janela.destroy()

        tk.Button(janela, text="Salvar", command=salvar).grid(row=len(campos_cadastro), column=0, columnspan=2)

    def abrir_edicao():
        janela = tk.Toplevel()
        janela.title(f"Editar {titulo}")
        entradas = []
        for i, campo in enumerate(campos_edicao):
            tk.Label(janela, text=campo).grid(row=i, column=0)
            entrada = tk.Entry(janela)
            entrada.grid(row=i, column=1)
            entradas.append(entrada)

        def atualizar():
            try:
                id = int(entradas[0].get())
                valores = [e.get() or None for e in entradas[1:]]
                edicao_func(id, *valores)
                messagebox.showinfo("Sucesso", f"{titulo} atualizado.")
                janela.destroy()
            except ValueError:
                messagebox.showerror("Erro", "ID inválido.")

        tk.Button(janela, text="Atualizar", command=atualizar).grid(row=len(campos_edicao), column=0, columnspan=2)

    tk.Button(menu, text=f"Cadastrar {titulo}", width=30, command=abrir_cadastro).pack(pady=5)
    tk.Button(menu, text=f"Consultar {titulo}", width=30, command=consulta_func).pack(pady=5)
    tk.Button(menu, text=f"Editar {titulo}", width=30, command=abrir_edicao).pack(pady=5)

def abrir_menu_empresa():
    abrir_menu("Empresa", cadastrar_empresa, consultar_empresas, editar_empresa,
               ["Nome", "CNPJ", "Situação"], ["ID", "Novo Nome", "Novo CNPJ", "Nova Situação"])

def abrir_menu_turma():
    abrir_menu("Turma", cadastrar_turma, consultar_turmas, editar_turma,
               ["Nome da Turma", "Horário Entrada", "Horário Saída", "Situação"],
               ["ID", "Novo Nome", "Nova Entrada", "Nova Saída", "Nova Situação"])
def abrir_menu_aprendiz():
    def abrir_cadastro_aprendiz():
        janela = tk.Toplevel()
        janela.title("Cadastrar Aprendiz")

        conn = sqlite3.connect("dados/ponto.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome FROM turma WHERE situacao = 'Ativo'")
        turmas = cursor.fetchall()
        cursor.execute("SELECT id, nome FROM empresa WHERE situacao = 'Ativo'")
        empresas = cursor.fetchall()
        conn.close()

        tk.Label(janela, text="Nome").grid(row=0, column=0)
        nome = tk.Entry(janela)
        nome.grid(row=0, column=1)

        tk.Label(janela, text="CPF").grid(row=1, column=0)
        cpf = tk.Entry(janela)
        cpf.grid(row=1, column=1)

        tk.Label(janela, text="Código").grid(row=2, column=0)
        codigo = tk.Entry(janela)
        codigo.grid(row=2, column=1)

        tk.Label(janela, text="Turma").grid(row=3, column=0)
        turma_var = tk.StringVar(janela)
        turma_var.set(f"{turmas[0][0]} - {turmas[0][1]}" if turmas else "Nenhuma turma ativa")
        turma_menu = tk.OptionMenu(janela, turma_var, *([f"{t[0]} - {t[1]}" for t in turmas] if turmas else ["Nenhuma turma ativa"]))
        turma_menu.grid(row=3, column=1)

        tk.Label(janela, text="Empresa").grid(row=4, column=0)
        empresa_var = tk.StringVar(janela)
        empresa_var.set(f"{empresas[0][0]} - {empresas[0][1]}" if empresas else "Nenhuma empresa ativa")
        empresa_menu = tk.OptionMenu(janela, empresa_var, *([f"{e[0]} - {e[1]}" for e in empresas] if empresas else ["Nenhuma empresa ativa"]))
        empresa_menu.grid(row=4, column=1)

        tk.Label(janela, text="Situação").grid(row=5, column=0)
        situacao_var = tk.StringVar(janela)
        situacao_var.set("Ativo")
        situacao_menu = tk.OptionMenu(janela, situacao_var, "Ativo", "Rescindido", "Concluído")
        situacao_menu.grid(row=5, column=1)

        def salvar():
            if "Nenhuma" in turma_var.get() or "Nenhuma" in empresa_var.get():
                messagebox.showerror("Erro", "Turma ou empresa não selecionada.")
                return
            cadastrar_aprendiz(nome.get(), cpf.get(), codigo.get(),
                               turma_var.get().split(" - ")[0],
                               empresa_var.get().split(" - ")[0],
                               situacao_var.get())
            messagebox.showinfo("Sucesso", "Aprendiz cadastrado.")
            janela.destroy()

        tk.Button(janela, text="Salvar", command=salvar).grid(row=6, column=0, columnspan=2)

    def abrir_edicao_aprendiz():
        janela = tk.Toplevel()
        janela.title("Editar Aprendiz")
        campos = ["ID", "Novo Nome", "Novo CPF", "Novo Código", "Nova Turma", "Nova Empresa", "Nova Situação"]
        entradas = []
        for i, campo in enumerate(campos):
            tk.Label(janela, text=campo).grid(row=i, column=0)
            entrada = tk.Entry(janela)
            entrada.grid(row=i, column=1)
            entradas.append(entrada)

        def atualizar():
            try:
                editar_aprendiz(int(entradas[0].get()), *[e.get() or None for e in entradas[1:]])
                messagebox.showinfo("Sucesso", "Aprendiz atualizado.")
                janela.destroy()
            except ValueError:
                messagebox.showerror("Erro", "ID inválido.")

        tk.Button(janela, text="Atualizar", command=atualizar).grid(row=len(campos), column=0, columnspan=2)

    menu = tk.Toplevel()
    menu.title("Aprendiz")
    tk.Button(menu, text="Cadastrar Aprendiz", width=30, command=abrir_cadastro_aprendiz).pack(pady=5)
    tk.Button(menu, text="Consultar Aprendiz", width=30, command=consultar_aprendizes).pack(pady=5)
    tk.Button(menu, text="Editar Aprendiz", width=30, command=abrir_edicao_aprendiz).pack(pady=5)
def abrir_menu_registros():
    menu = tk.Toplevel()
    menu.title("Registros")

    def abrir_registro_ponto():
        janela = tk.Toplevel()
        janela.title("Registrar Ponto Automático")
        tk.Label(janela, text="Código do Aprendiz").grid(row=0, column=0)
        codigo = tk.Entry(janela)
        codigo.grid(row=0, column=1)

        def registrar():
            agora = datetime.datetime.now()
            data = agora.strftime("%Y-%m-%d")
            hora = agora.strftime("%H:%M")

            conn = sqlite3.connect("dados/ponto.db")
            cursor = conn.cursor()
            cursor.execute("""
                SELECT tipo FROM registro
                WHERE codigo = ? AND data = ?
                ORDER BY hora
            """, (codigo.get(), data))
            registros = cursor.fetchall()
            conn.close()

            if len(registros) == 0:
                tipo = "Entrada"
            elif len(registros) == 1 and registros[0][0] == "Entrada":
                tipo = "Saída"
            else:
                messagebox.showwarning("Limite atingido", "Já foram registrados Entrada e Saída hoje.")
                janela.destroy()
                return

            cadastrar_registro(codigo.get(), data, hora, tipo)
            messagebox.showinfo("Sucesso", f"{tipo} registrada às {hora}")
            janela.destroy()

        tk.Button(janela, text="Registrar", command=registrar).grid(row=1, column=0, columnspan=2)

    def abrir_cadastro_registro_manual():
        janela = tk.Toplevel()
        janela.title("Cadastrar Registro Manual")

        tk.Label(janela, text="Código do Aprendiz").grid(row=0, column=0)
        tk.Label(janela, text="Data (DDMMAAAA)").grid(row=1, column=0)
        tk.Label(janela, text="Hora (HH:MM)").grid(row=2, column=0)
        tk.Label(janela, text="Tipo").grid(row=3, column=0)

        codigo = tk.Entry(janela)
        data = tk.Entry(janela)
        hora = tk.Entry(janela)
        tipo = tk.StringVar(janela)
        tipo.set("Entrada")
        tipo_menu = tk.OptionMenu(janela, tipo, "Entrada", "Saída")

        codigo.grid(row=0, column=1)
        data.grid(row=1, column=1)
        hora.grid(row=2, column=1)
        tipo_menu.grid(row=3, column=1)

        def formatar_data(data_str):
            if len(data_str) == 8 and data_str.isdigit():
                return f"{data_str[4:8]}-{data_str[2:4]}-{data_str[0:2]}"
            return None

        def salvar():
            data_formatada = formatar_data(data.get())
            if not data_formatada:
                messagebox.showerror("Erro", "Formato de data inválido. Use DDMMAAAA.")
                return
            cadastrar_registro(codigo.get(), data_formatada, hora.get(), tipo.get())
            messagebox.showinfo("Sucesso", "Registro manual salvo.")
            janela.destroy()

        tk.Button(janela, text="Salvar", command=salvar).grid(row=4, column=0, columnspan=2)

    def abrir_edicao_ponto():
        janela = tk.Toplevel()
        janela.title("Editar Registro de Ponto")

        tk.Label(janela, text="ID do Registro").grid(row=0, column=0)
        tk.Label(janela, text="Nova Data (DDMMAAAA)").grid(row=1, column=0)
        tk.Label(janela, text="Nova Hora (HH:MM)").grid(row=2, column=0)
        tk.Label(janela, text="Novo Tipo").grid(row=3, column=0)
        tk.Label(janela, text="Justificativa").grid(row=4, column=0)

        id_registro = tk.Entry(janela)
        nova_data = tk.Entry(janela)
        nova_hora = tk.Entry(janela)
        novo_tipo = tk.StringVar(janela)
        novo_tipo.set("Entrada")
        tipo_menu = tk.OptionMenu(janela, novo_tipo, "Entrada", "Saída")
        justificativa = tk.Entry(janela)

        id_registro.grid(row=0, column=1)
        nova_data.grid(row=1, column=1)
        nova_hora.grid(row=2, column=1)
        tipo_menu.grid(row=3, column=1)
        justificativa.grid(row=4, column=1)

        def formatar_data(data_str):
            if len(data_str) == 8 and data_str.isdigit():
                return f"{data_str[4:8]}-{data_str[2:4]}-{data_str[0:2]}"
            return None

        def atualizar():
            try:
                id_valor = int(id_registro.get())
                data_formatada = formatar_data(nova_data.get()) if nova_data.get() else None
                editar_registro(
                    id_valor,
                    data_formatada,
                    nova_hora.get() or None,
                    novo_tipo.get() or None,
                    justificativa.get() or None
                )
                messagebox.showinfo("Sucesso", "Registro atualizado.")
                janela.destroy()
            except ValueError:
                messagebox.showerror("Erro", "ID inválido.")

        tk.Button(janela, text="Atualizar", command=atualizar).grid(row=5, column=0, columnspan=2)

    tk.Button(menu, text="🕒 Registrar Ponto Automático", width=30, command=abrir_registro_ponto).pack(pady=5)
    tk.Button(menu, text="📝 Cadastrar Registro Manual", width=30, command=abrir_cadastro_registro_manual).pack(pady=5)
    tk.Button(menu, text="✏️ Editar Registro", width=30, command=abrir_edicao_ponto).pack(pady=5)
    tk.Button(menu, text="📋 Consultar Registros", width=30, command=consultar_registros).pack(pady=5)
def abrir_relatorio_empresa_turma():
    janela = tk.Toplevel()
    janela.title("Relatório por Empresa e Turma")

    conn = sqlite3.connect("dados/ponto.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM empresa WHERE situacao = 'Ativo'")
    empresas = cursor.fetchall()
    cursor.execute("SELECT id, nome FROM turma WHERE situacao = 'Ativo'")
    turmas = cursor.fetchall()
    conn.close()

    tk.Label(janela, text="Empresa").grid(row=0, column=0)
    empresa_var = tk.StringVar(janela)
    empresa_var.set(f"{empresas[0][0]} - {empresas[0][1]}")
    empresa_menu = tk.OptionMenu(janela, empresa_var, *[f"{e[0]} - {e[1]}" for e in empresas])
    empresa_menu.grid(row=0, column=1)

    tk.Label(janela, text="Turma").grid(row=1, column=0)
    turma_var = tk.StringVar(janela)
    turma_var.set(f"{turmas[0][0]} - {turmas[0][1]}")
    turma_menu = tk.OptionMenu(janela, turma_var, *[f"{t[0]} - {t[1]}" for t in turmas])
    turma_menu.grid(row=1, column=1)

    tk.Label(janela, text="Data Inicial (DDMMAAAA)").grid(row=2, column=0)
    data_ini = tk.Entry(janela)
    data_ini.grid(row=2, column=1)

    tk.Label(janela, text="Data Final (DDMMAAAA)").grid(row=3, column=0)
    data_fim = tk.Entry(janela)
    data_fim.grid(row=3, column=1)

    def formatar_data(data_str):
        if len(data_str) == 8 and data_str.isdigit():
            return f"{data_str[4:8]}-{data_str[2:4]}-{data_str[0:2]}"
        return None

    def gerar():
        emp_id = empresa_var.get().split(" - ")[0]
        tur_id = turma_var.get().split(" - ")[0]
        ini = formatar_data(data_ini.get())
        fim = formatar_data(data_fim.get())

        if not ini or not fim:
            messagebox.showerror("Erro", "Formato de data inválido. Use DDMMAAAA.")
            return

        conn = sqlite3.connect("dados/ponto.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT a.nome, r.data, r.hora, r.tipo
            FROM registro r
            JOIN aprendiz a ON r.codigo = a.codigo
            WHERE a.empresa_id = ? AND a.turma_id = ?
            AND r.data BETWEEN ? AND ?
            ORDER BY a.nome, r.data, r.hora
        """, (emp_id, tur_id, ini, fim))
        resultados = cursor.fetchall()
        conn.close()

        relatorio = tk.Toplevel()
        relatorio.title("Resultado do Relatório")
        texto = tk.Text(relatorio, width=80, height=25)
        texto.pack()
        for linha in resultados:
            texto.insert(tk.END, f"{linha[0]} | {linha[1]} | {linha[2]} | {linha[3]}\n")

        tk.Button(relatorio, text="Exportar para Excel", command=lambda: exportar_excel(resultados)).pack(pady=5)
        tk.Button(relatorio, text="Exportar para PDF", command=lambda: exportar_pdf(resultados)).pack(pady=5)

# Interface principal com controle de acesso
def abrir_interface_principal(tipo_usuario, usuario_logado):
    janela = tk.Tk()
    janela.title("Sistema de Ponto INAT")

    tk.Label(janela, text=f"Bem-vindo ({tipo_usuario})", font=("Arial", 14)).pack(pady=10)

    if tipo_usuario == "ADM":
        tk.Button(janela, text="🏢 Empresas", width=30, command=abrir_menu_empresa).pack(pady=5)
        tk.Button(janela, text="🏫 Turmas", width=30, command=abrir_menu_turma).pack(pady=5)
        tk.Button(janela, text="👨‍🎓 Aprendizes", width=30, command=abrir_menu_aprendiz).pack(pady=5)
        tk.Button(janela, text="📊 Relatório por Empresa/Turma", width=30, command=abrir_relatorio_empresa_turma).pack(pady=5)
        tk.Button(janela, text="🔐 Gerenciar Usuários", width=30, command=abrir_menu_usuarios).pack(pady=5)

    tk.Button(janela, text="📂 Registros", width=30, command=abrir_menu_registros).pack(pady=5)
    tk.Button(janela, text="🚪 Sair", width=30, command=janela.destroy).pack(pady=20)
    janela.mainloop()

# Menu de criação de usuários (ADM)
def abrir_menu_usuarios():
    janela = tk.Toplevel()
    janela.title("Criar Novo Usuário")

    tk.Label(janela, text="Novo Usuário").grid(row=0, column=0)
    tk.Label(janela, text="Senha").grid(row=1, column=0)
    tk.Label(janela, text="Tipo").grid(row=2, column=0)

    usuario = tk.Entry(janela)
    senha = tk.Entry(janela, show="*")
    tipo = tk.StringVar(janela)
    tipo.set("PADRAO")
    tipo_menu = tk.OptionMenu(janela, tipo, "ADM", "PADRAO")

    usuario.grid(row=0, column=1)
    senha.grid(row=1, column=1)
    tipo_menu.grid(row=2, column=1)

    def criar():
        import hashlib
        conn = sqlite3.connect("dados/ponto.db")
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO usuarios (usuario, senha_hash, tipo) VALUES (?, ?, ?)",
                           (usuario.get(), hashlib.sha256(senha.get().encode()).hexdigest(), tipo.get()))
            conn.commit()
            messagebox.showinfo("Sucesso", "Usuário criado.")
            janela.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Usuário já existe.")
        conn.close()

    tk.Button(janela, text="Criar", command=criar).grid(row=3, column=0, columnspan=2)
if __name__ == "__main__":
    print("Iniciando interface principal...")
    try:
        abrir_interface_principal("ADM", "admin")  # ou "PADRAO", "usuario"
    except Exception as e:
        print(f"Erro ao abrir interface: {e}")
