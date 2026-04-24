from tkinter import *
import os

tela = Tk()
tela.geometry("500x5000+900+100")

agenda = "Aula7/agenda2.txt"

label_nome = Label(tela, text= "Nome:")
label_nome.grid(column=1,row=1,padx=20,pady=20)
nome = Entry(tela, text= "")
nome.grid(column=1,row=1,padx=20,pady=20)

label_idade = Label(tela, text= "Idade:")
label_idade.grid(column=1,row=2,padx=20,pady=20)
idade = Entry(tela, text= "")
idade.grid(column=1, row=2,padx=20,pady=20)

label_pais = Label(tela, text= "País:")
label_pais.grid(column=1,row=3,padx=20,pady=20)
pais = Entry(tela, text= "")
pais.grid(column=1, row=3,padx=20,pady=20)



def adicionar_info(nome):
    nome2 = nome.get()
    with open(agenda, "a") as a:
        a.write(nome2 + "/n")
    info = nome.get()



def pesquisar_info():
    info = nome.get()
    with open(agenda, "r") as r:
        for linha in a:
            if info.lower() in linha.lower():
                print("a")
add_info = Button(tela, text="Adicionar informação", command=adicionar_info)
add_info.grid(column=1, row=4, padx=20, pady=40)

tela.mainloop()

