import tkinter as tk
from tkinter import messagebox
from backend import cadastro_cliente #impotando o backend
def cadastrar_cliente_front():
    nome = entry_nome.get()
    idade = entry_idade.get()
    if not idade.isdigit():
        messagebox.showwarning("Erro", "Idade deve ser um número.")
        return
    if idade and int(idade) <18:
        messagebox.showwarning("Erro", "Idade deve ser maior ou igual a 18 anos.")
        return
    email = entry_email.get()
    if nome and idade and email:
        cadastro_cliente(nome, idade, email)
        messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")
        entry_nome.delete(0, tk.END)
        entry_idade.delete(0, tk.END)
        entry_email.delete(0, tk.END)
    else:
        messagebox.showwarning("Erro", "Por favor, preencha todos os campos.")
root = tk.Tk()
root.title("Cadastro de Clientes")
label_nome = tk.Label(root, text="Nome:")
label_nome.grid(row=0, column=0, padx=10, pady=10)
entry_nome = tk.Entry(root)
entry_nome.grid(row=0, column=1, padx=10, pady=10)
label_idade = tk.Label(root, text="Idade:")
label_idade.grid(row=1, column=0, padx=10, pady=10
)
entry_idade = tk.Entry(root)
entry_idade.grid(row=1, column=1, padx=10, pady=10)
label_email = tk.Label(root, text="Email:")
label_email.grid(row=2, column=0, padx=10, pady=10)
entry_email = tk.Entry(root)
entry_email.grid(row=2, column=1, padx=10, pady=10)
button_cadastrar = tk.Button(root, text="Cadastrar", command=cadastrar_cliente_front)
button_cadastrar.grid(row=3, column=0, columnspan=2, pady=10)
root.mainloop()

