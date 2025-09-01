import mysql.connector
import tkinter as tk
from tkinter import Toplevel, messagebox, Listbox
from datetime import datetime, timedelta

bd = mysql.connector.connect (
    host = "localhost",
    user = "root",
    password = "root",
    database = "biblioteca"
)

cursor = bd.cursor()
#funções
def cadastro_usuario(nome, email, janela):
    cursor.execute("insert into usuario (nome, email) values (%s, %s)", (nome, email))
    bd.commit()
    messagebox.showinfo("Sucesso", "Usuário Cadastrado!", parent=janela)

def cadastro_livros(nome, genero, autor, descricao, disponivel,janela):
    cursor.execute("insert into livro (nome, genero, autor, descricao, disponivel) values (%s, %s, %s, %s, %s)", (nome, genero, autor, descricao, disponivel))
    bd.commit()
    messagebox.showinfo("Sucesso", "Livro Cadastrado!", parent=janela)

def emprestimos(id_usuario, id_livro, janela):
    hoje= datetime.today().date()
    devolucao = hoje + timedelta(days=7)
    cursor.execute("select disponivel from livro where id= %s",(id_livro,))
    resultado = cursor.fetchone()
    if resultado and resultado[0]:
        cursor.execute("INSERT INTO emprestimos (id_usuario, id_livro, data_emprestimo, data_devolucao) VALUES (%s,%s,%s,%s)", (id_usuario, id_livro, hoje, devolucao))
        cursor.execute("UPDATE livro SET disponivel = FALSE WHERE id = %s", (id_livro,))
        bd.commit()
        messagebox.showinfo("Sucesso", "Livro emprestado", parent = janela)
    else:
        messagebox.showinfo("Erro", "Livro não disponivel", parent = janela)

def devolver_livro(id_livro, janela):
    cursor.execute("UPDATE emprestimos SET devolvido = TRUE WHERE id_livro = %s AND devolvido = FALSE", (id_livro,))
    cursor.execute("UPDATE livro SET disponivel = TRUE WHERE id = %s", (id_livro,))
    bd.commit()
    messagebox.showinfo("Sucesso", "Livro devolvido!", parent=janela)

#telas
def tela_cadastro():
    janela=Toplevel()
    janela.title("Cadastro de usuário")
    janela.geometry("800x600")
    janela.config(bg= "#A38068")
    tk.Label(janela, text="⋆₊˚⊹♡Cadastro de usuário♡⊹˚₊⋆", bg="#A38068", font=("Arial", 22, "bold"), fg="pink").pack(pady=20)

    tk.Label(janela, text="Nome:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_nome= tk.Entry(janela)
    entrada_nome.pack()

    tk.Label(janela, text="Email:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_email= tk.Entry(janela)
    entrada_email.pack()

    tk.Button(janela, text="Cadastrar Usuário", bg="#A38068", font=("Arial", 12, "bold"), fg="pink" ,command=lambda: cadastro_usuario(entrada_nome.get(), entrada_email.get(), janela)).pack(pady=20)


def tela_livro():
    janela=Toplevel()
    janela.title("Cadastro de livros")
    janela.geometry("800x600")
    janela.config(bg= "#A38068")
    tk.Label(janela, text="⋆₊˚⊹♡Cadastro de Livros♡⊹˚₊⋆", bg="#A38068", font=("Arial", 22, "bold"), fg="pink").pack(pady=20)

    tk.Label(janela, text="Nome do livro:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_nome= tk.Entry(janela)
    entrada_nome.pack()

    tk.Label(janela, text="Gênero:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_genero= tk.Entry(janela)
    entrada_genero.pack()

    tk.Label(janela, text="Autor:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_autor= tk.Entry(janela)
    entrada_autor.pack()

    tk.Label(janela, text="Descrição:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_descricao= tk.Entry(janela)
    entrada_descricao.pack()

    tk.Label(janela, text="Disponível: (1= Sim, 0= Não)", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_disp= tk.Entry(janela)
    entrada_disp.insert(0, "1")
    entrada_disp.pack()


    tk.Button(janela, text="Cadastrar Livro", bg="#A38068", font=("Arial", 12, "bold"), fg="pink" ,command=lambda: cadastro_livros(entrada_nome.get(), entrada_genero.get(),entrada_autor.get(),entrada_descricao.get(), int(entrada_disp.get()), janela)).pack(pady=20)


def disponiveis():
    janela = Toplevel()
    janela.title("Livros disponiveis")
    janela.geometry("800x600")
    janela.config(bg= "#A38068")

    lista = Listbox(janela, width=50)
    lista.pack(pady=10)
    cursor.execute("SELECT id, nome, genero, autor, descricao, disponivel FROM livro WHERE disponivel = TRUE")
    for x in cursor.fetchall():
        lista.insert(tk.END, f"{x[0]} - {x[1]} ({x[2]})")


def tela_emprestimos():
    janela=Toplevel()
    janela.title("Gerenciar emprestimos")
    janela.geometry("800x600")
    janela.config(bg= "#A38068")
    tk.Label(janela, text="⋆₊˚⊹♡Gerenciar Emprestimos♡⊹˚₊⋆", bg="#A38068", font=("Arial", 22, "bold"), fg="pink").pack(pady=20)

    tk.Label(janela, text="ID do Livro:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_id_livro= tk.Entry(janela)
    entrada_id_livro.pack()

    tk.Label(janela, text="ID do Usuário:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_id_usuario= tk.Entry(janela)
    entrada_id_usuario.pack()

    tk.Button(janela, text="Emprestar livro", bg="#A38068", font=("Arial", 12, "bold"), fg="pink" ,command=lambda: emprestimos(entrada_id_usuario.get(), entrada_id_livro.get(), janela)).pack(pady=20)

def devolver():
    janela=Toplevel()
    janela.title("Devolução de livros")
    janela.geometry("800x600")
    janela.config(bg= "#A38068")

    tk.Label(janela, text="ID do Livro:", bg="#A38068", font=("Arial", 12, "bold"), fg="pink").pack()
    entrada_id_livro = tk.Entry(janela)
    entrada_id_livro.pack()

    tk.Button(janela, text="Devolver Livro", bg="#A38068", font=("Arial", 12, "bold"), fg="pink" ,command=lambda: devolver_livro(entrada_id_livro.get(), janela)).pack(pady=20)

#tela inicial
janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("800x600")
janela.config(bg= "#A38068")
tk.Label(janela, text="౨ৎ⋆˚⟡˖ ࣪Bem-vindo à biblioteca! ˖⟡˚⋆౨ৎ", bg="#A38068", font=("Arial", 22, "bold"), fg="pink").pack(pady=20)
tk.Button(janela, text= "Cadastrar usuário", bg="#A38068", font=("Arial", 12, "bold"), fg="pink" ,command=tela_cadastro).pack(pady=20)
tk.Button(janela, text= "Cadastrar livros", bg="#A38068",font=("Arial", 12, "bold"), fg="pink" ,command=tela_livro).pack(pady=20)
tk.Button(janela, text= "Ver diponíveis",bg="#A38068",font=("Arial", 12, "bold"), fg="pink" ,command=disponiveis).pack(pady=20)
tk.Button(janela, text="Emprestimos",bg="#A38068", font=("Arial", 12, "bold"), fg="pink" ,command=tela_emprestimos).pack(pady=20)
tk.Button(janela, text= "Devolver Livros",bg="#A38068",font=("Arial", 12, "bold"), fg="pink" , command=devolver).pack(pady=20)



janela.mainloop()