# 1 - Importar as bibliotecas
import tkinter as tk
# 2 - Criar funções
def click(num):
    entry.insert(tk.END,num)

def clear():
    entry.delete(0, tk.END)

def calcular():
    try:
        result=eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Erro")

# 3 - Janela principal e titulo




root = tk.Tk()
root.title("Calculadora")

# Tema escuro
bg_color = "#23272f"
fg_color = "#f8f8f2"
btn_bg = "#44475a"
btn_fg = "#f8f8f2"
op_bg = "#6272a4"
op_fg = "#fff"
eq_bg = "#50fa7b"
eq_fg = "#222"
clear_bg = "#ff5555"
clear_fg = "#fff"

root.configure(bg=bg_color)

# Centralizar janela na tela
root.update_idletasks()
largura = 340
altura = 480
x = (root.winfo_screenwidth() // 2) - (largura // 2)
y = (root.winfo_screenheight() // 2) - (altura // 2)
root.geometry(f"{largura}x{altura}+{x}+{y}")

# Label com o nome da calculadora
label_nome = tk.Label(root, text="Calculadora Simples", font=("Arial", 20, "bold"), bg=bg_color, fg=fg_color, pady=16)
label_nome.grid(row=0, column=0, columnspan=4, sticky="nsew")

# 4 - Campo de entrada e o campo de resultado
entry = tk.Entry(root, width=20, borderwidth=0, font=("Arial", 22), justify="right", bg="#282a36", fg=fg_color, insertbackground=fg_color)
entry.grid(row=1, column=0, columnspan=4, padx=10, pady=10, ipady=10)

# 5 - Botões


botoes = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', 'C', '+',
    '='
]


# 6 - loop
row, col = 2, 0

for b in botoes:
    if b == "C":
        action = clear
        btn_color = clear_bg
        btn_fg = clear_fg
    elif b == "=":
        action = calcular
        btn_color = eq_bg
        btn_fg = eq_fg
    elif b in {"+", "-", "*", "/"}:
        action = lambda x=b: click(x)
        btn_color = op_bg
        btn_fg = op_fg
    else:
        action = lambda x=b: click(x)
        btn_color = btn_bg
        btn_fg = btn_fg

    btn = tk.Button(root, text=b, width=5, height=2, command=action, bg=btn_color, fg=btn_fg, activebackground="#444", activeforeground="#fff", font=("Arial", 18, "bold"), bd=0, highlightthickness=0, relief="flat", cursor="hand2")
    btn.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")

    col += 1
    if col > 3:
        col = 0
        row += 1

# Tornar as colunas e linhas responsivas
for i in range(4):
    root.grid_columnconfigure(i, weight=1)
for i in range(2, row+1):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()