import os
import tkinter as tk
from tkinter import messagebox
from datetime import date

import banco
import exportar

os.chdir(os.path.dirname(os.path.abspath(__file__)))



def salvar():
    try:
        centavos = round(float(campo_valor.get().replace(',', '.')) * 100)

    except (ValueError, OverflowError):
        centavos = 0

    categoria = campo_categoria.get().strip().capitalize()

    if centavos <= 0 or not categoria:
        messagebox.showerror("Erro", "Informe um valor positivo e uma categoria.")
        return

    banco.adicionar(centavos, categoria, date.today().isoformat())
    campo_valor.delete(0, tk.END)
    campo_categoria.delete(0, tk.END)
    messagebox.showinfo("Sucesso", "Gasto salvo!")


def abrir_planilha():
    try:
        exportar.exportar_xlsx(banco.listar())
        os.startfile('gastos.xlsx')
    except PermissionError:
        messagebox.showerror("Erro", "Não foi possível criar o arquivo. Feche a planilha se estiver aberto e tente novamente.")

def apagar():
    texto = campo_id.get().strip()

    if not texto.isdecimal():
        messagebox.showerror("Erro", "Informe um ID válido.")
        return

    if not messagebox.askyesno("Confirmar", f"Apagar o gasto {texto}?"):
        return

    if banco.apagar(int(texto)):
        campo_id.delete(0, tk.END)
        messagebox.showinfo("Pronto", "Gasto apagado!")
    else:
        messagebox.showerror("Erro", "ID não encontrado.")

janela = tk.Tk()
janela.title("Controle de Gastos")
janela.iconbitmap("icone.ico")

tk.Label(janela, text="Valor (R$)").pack(padx=40, pady=(15, 0))
campo_valor = tk.Entry(janela)
campo_valor.pack()

tk.Label(janela, text='Categoria').pack(pady=(10, 0))
campo_categoria = tk.Entry(janela)
campo_categoria.pack()

tk.Button(janela, text="Salvar Gasto", command=salvar).pack(pady=(15, 5))
tk.Button(janela, text="Abrir no Excel", command=abrir_planilha).pack(pady=(5, 15))

tk.Label(janela, text="ID para apagar").pack()
campo_id = tk.Entry(janela)
campo_id.pack()

tk.Button(janela, text="Apagar gasto", command=apagar).pack(pady=(10, 15))

janela.mainloop()           

