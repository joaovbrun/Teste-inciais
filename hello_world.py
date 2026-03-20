import tkinter as tk
from tkinter import simpledialog, messagebox

def main():
    # Cria a janela principal
    root = tk.Tk()
    root.withdraw()  # Esconde a janela principal
    
    # Pede o nome do usuário
    nome = simpledialog.askstring("Entrada", "Qual é o seu nome?")
    
    # Se o usuário cancelou ou não digitou nada
    if nome is None or nome.strip() == "":
        messagebox.showerror("Erro", "Nome não foi fornecido!")
        root.destroy()
        return
    
    # Cria uma nova janela para mostrar a mensagem
    janela_resultado = tk.Tk()
    janela_resultado.title("Resultado")
    janela_resultado.geometry("400x200")
    
    # Cria um label com a mensagem
    label = tk.Label(
        janela_resultado,
        text=f"Hello World, {nome}!!",
        font=("Arial", 20),
        pady=20
    )
    label.pack()
    
    # Cria um botão para fechar
    botao_fechar = tk.Button(
        janela_resultado,
        text="Fechar",
        command=janela_resultado.quit,
        font=("Arial", 12),
        padx=20,
        pady=10
    )
    botao_fechar.pack()
    
    janela_resultado.mainloop()
    root.destroy()

if __name__ == "__main__":
    main()