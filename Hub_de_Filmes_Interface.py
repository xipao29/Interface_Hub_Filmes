# Importações e Declarações

import customtkinter as ct; import json; import os
Filmes_assistidos = Filmes_para_assistir = []

# Tela e seus Aspectos

tela = ct.CTk()
tela.minsize(height=500, width=500)
tela.maxsize(height=500, width=500)
tela.title("Hub de Filmes 🎬")

tela.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), weight=1)
tela.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), weight=1)

frame = ct.CTkFrame(tela, width=500, height=500, fg_color="#242424")
frame.grid_columnconfigure(0, weight=1)
frame.grid_rowconfigure(0, weight=1)
frame.grid(row=10, column=10)

# Funções dos Widgets

def voltar():
    global frame_2; global frame; global botao_5

    frame.grid_forget(); frame_2.grid_forget()
    botao_5.grid_forget()

    frame = ct.CTkFrame(tela, width=500, height=500, fg_color="#242424")
    frame.grid_columnconfigure(0, weight=1)
    frame.grid_rowconfigure(0, weight=1)
    frame.grid(row=10, column=10)

    botao_1 = ct.CTkButton(frame, command=listar_assistidos, text="Filmes Assistidos 📃", font=("Cascadia Code", 14),\
    height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_1.grid(row=7, column=10, pady=10)
    botao_2 = ct.CTkButton(frame, command=listar_assistir, text="Filmes para Assistir 📋", font=("Cascadia Code", 14),\
    height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_2.grid(row=8, column=10, pady=10)
    botao_3 = ct.CTkButton(frame, command=onde_adicionar, text="Adicionar Filmes ➕", font=("Cascadia Code", 14),\
    height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_3.grid(row=9, column=10, pady=10)
    botao_4 = ct.CTkButton(frame, command=onde_remover, text="Retirar Filmes ➖", font=("Cascadia Code", 14),\
    height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_4.grid(row=10, column=10, pady=10)

def listar_assistidos():
    global frame_2; global frame; global botao_5

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget(); botao_4.grid_forget()
    frame.grid_forget(); frame.grid_remove()

    frame_2 = ct.CTkScrollableFrame(tela, width=500, height=500, fg_color="#242424")
    frame_2.grid(row=0, column=0, columnspan=21, sticky="nsew", padx=5, pady=5)
    frame_2.grid_columnconfigure(0, weight=1)
    frame_2.grid_rowconfigure(0, weight=1)

    if os.path.exists("Filmes_assistidos.json"):
        with open("Filmes_assistidos.json", "r") as arquivo:
            Filmes_assistidos = json.load(arquivo)
    else:
        Filmes_assistidos = []
    for i, filmes in enumerate(Filmes_assistidos):
        ct.CTkLabel(frame_2, text=f"({i+1}) {filmes}", anchor="center")\
            .grid(row=i, column=0, pady=2.5, sticky="ew")
    botao_5 = ct.CTkButton(tela, command=voltar, text="Voltar 🔙", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_5.grid(row=(i+1), column=10, pady=15)

def listar_assistir():
    global frame_2; global frame; global botao_5

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget(); botao_4.grid_forget()
    frame.grid_forget(); frame.grid_remove()

    frame_2 = ct.CTkScrollableFrame(tela, width=500, height=425, fg_color="#242424")
    frame_2.grid(row=0, column=0, columnspan=21, sticky="nsew", padx=5, pady=5)
    frame_2.grid_columnconfigure(0, weight=1)
    frame_2.grid_rowconfigure(0, weight=1)

    if os.path.exists("Filmes_para_assistir.json"):
        with open("Filmes_para_assistir.json", "r") as arquivo:
            Filmes_para_assistir = json.load(arquivo)
    else:
        Filmes_para_assistir = []
    for i, filmes in enumerate(Filmes_para_assistir):
        ct.CTkLabel(frame_2, text=f"({i+1}) {filmes}", anchor="center")\
            .grid(row=i, column=0, pady=2.5, sticky="ew")
    botao_5 = ct.CTkButton(tela, command=voltar, text="Voltar 🔙", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_5.grid(row=1, column=10, pady=10)

def botoes_assistir():
    global adicionar_filmes_assistir; global botao_9

    botao_1.grid_forget(); botao_2.grid_forget; botao_3.grid_forget()
    botao_4.grid_forget(); botao_6.grid_forget(); botao_7.grid_forget()

    adicionar_filmes_assistir = ct.CTkEntry(frame_2, width=300, font=("Cascadia Code", 14))
    adicionar_filmes_assistir.grid(row=0, column=5)

    botao_9 = ct.CTkButton(frame_2, command=adicionar_assistir, text="Adicionar ➕", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_9.grid(row=20, column=5, pady=5)

def botoes_assistir_2():
    global remover_filmes_assistir; global botao_11

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget()
    botao_4.grid_forget(); botao_6.grid_forget(); botao_7.grid_forget()

    remover_filmes_assistir = ct.CTkEntry(frame_2, width=300, font=("Cascadia Code", 14))
    remover_filmes_assistir.grid(row=0, column=5)

    botao_11 = ct.CTkButton(frame_2, command=remover_assistir, text="Retirar ➖", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_11.grid(row=20, column=5, pady=5)   

def botoes_assistidos():
    global adicionar_filmes_assistidos; global botao_8

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget()
    botao_4.grid_forget(); botao_6.grid_forget(); botao_7.grid_forget()

    adicionar_filmes_assistidos = ct.CTkEntry(frame_2, width=300, font=("Cascadia Code", 14))
    adicionar_filmes_assistidos.grid(row=0, column=5)

    botao_8 = ct.CTkButton(frame_2, command=adicionar_assistidos, text="Adicionar ➕", font=("Cascadia Code", 14),\
    height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_8.grid(row=20, column=5, pady=5)

def botoes_assistidos_2():
    global remover_filmes_assistidos; global botao_10

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget()
    botao_4.grid_forget(); botao_6.grid_forget(); botao_7.grid_forget()

    remover_filmes_assistidos = ct.CTkEntry(frame_2, width=300, font=("Cascadia Code", 14))
    remover_filmes_assistidos.grid(row=0, column=5)

    botao_10 = ct.CTkButton(frame_2, command=remover_assistidos, text="Retirar ➖", font=("Cascadia Code", 14),\
    height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_10.grid(row=20, column=5, pady=5)

def remover_assistir():
    global Filmes_para_assistir

    if os.path.exists("Filmes_para_assistir.json"):
        with open("Filmes_para_assistir.json", "r") as arquivo:
            Filmes_para_assistir = json.load(arquivo)
    else: 
        Filmes_para_assistir = []
    del Filmes_para_assistir[(int(remover_filmes_assistir.get())-1)]
    with open("Filmes_para_assistir.json", "w") as arquivo:
        json.dump(Filmes_para_assistir, arquivo)

def adicionar_assistir():
    global Filmes_para_assistir

    if os.path.exists("Filmes_para_assistir.json"):
        with open("Filmes_para_assistir.json", "r") as arquivo:
            Filmes_para_assistir = json.load(arquivo)
    else: 
        Filmes_para_assistir = []
    Filmes_para_assistir.append(adicionar_filmes_assistir.get())
    with open("Filmes_para_assistir.json", "w") as arquivo:
        json.dump(Filmes_para_assistir, arquivo)

def remover_assistidos():
    global Filmes_assistidos

    if os.path.exists("Filmes_assistidos.json"):
        with open("Filmes_assistidos.json", "r") as arquivo:
            Filmes_assistidos = json.load(arquivo)
    else: 
        Filmes_assistidos = []
    del Filmes_assistidos[(int(remover_filmes_assistidos.get())-1)]
    with open("Filmes_assistidos.json", "w") as arquivo:
        json.dump(Filmes_assistidos, arquivo)

def adicionar_assistidos():
    global Filmes_assistidos

    if os.path.exists("Filmes_assistidos.json"):
        with open("Filmes_assistidos.json", "r") as arquivo:
            Filmes_assistidos = json.load(arquivo)
    else: 
        Filmes_assistidos = []
    Filmes_assistidos.append(adicionar_filmes_assistidos.get())
    with open("Filmes_assistidos.json", "w") as arquivo:
        json.dump(Filmes_assistidos, arquivo)

def onde_adicionar():
    global frame_2; global frame; global botao_5; global botao_6; global botao_7

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget(); botao_4.grid_forget()
    frame.grid_forget()

    frame_2 = ct.CTkFrame(tela, width=500, height=500, fg_color="#242424")
    frame_2.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), weight=1)
    frame_2.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), weight=1)
    frame_2.grid(row=10, column=0, columnspan=21, sticky="nsew", padx=5, pady=5)

    botao_6 = ct.CTkButton(frame_2, command=botoes_assistidos, text="Filmes Assistidos 📃", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_6.grid(row=5, column=5, pady=10)
    botao_7 = ct.CTkButton(frame_2, command=botoes_assistir, text="Filmes para Assistir 📋", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_7.grid(row=10, column=5, pady=10)
    botao_5 = ct.CTkButton(tela, command=voltar, text="Voltar 🔙", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242", text_color="White",\
    hover_color="#353535", width=220, border_spacing=0.5)
    botao_5.grid(row=21, column=10, pady=20)

def onde_remover():
    global frame_2; global frame; global botao_5; global botao_6; global botao_7

    botao_1.grid_forget(); botao_2.grid_forget(); botao_3.grid_forget(); botao_4.grid_forget()
    frame.grid_forget(); frame.grid_remove()

    frame_2 = ct.CTkFrame(tela, width=500, height=500, fg_color="#242424")
    frame_2.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), weight=1)
    frame_2.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20), weight=1)
    frame_2.grid(row=10, column=0, columnspan=21, sticky="nsew", padx=5, pady=5)

    botao_6 = ct.CTkButton(frame_2, command=botoes_assistidos_2, text="Filmes Assistidos 📃", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252",\
    fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_6.grid(row=5, column=5, pady=10)
    botao_7 = ct.CTkButton(frame_2, command=botoes_assistir_2, text="Filmes para Assistir 📋", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252",\
    fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_7.grid(row=10, column=5, pady=10)
    botao_5 = ct.CTkButton(tela, command=voltar, text="Voltar 🔙", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252", fg_color="#424242",\
    text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
    botao_5.grid(row=21, column=10, pady=20)

# Widgets Primários

botao_1 = ct.CTkButton(frame, command=listar_assistidos, text="Filmes Assistidos 📃", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252",\
fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
botao_1.grid(row=7, column=10, pady=10)
botao_2 = ct.CTkButton(frame, command=listar_assistir, text="Filmes para Assistir 📋", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252",\
fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
botao_2.grid(row=9, column=10, pady=10)
botao_3 = ct.CTkButton(frame, command=onde_adicionar, text="Adicionar Filmes ➕", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252",\
fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
botao_3.grid(row=10, column=10, pady=10)
botao_4 = ct.CTkButton(frame, command=onde_remover, text="Retirar Filmes ➖", font=("Cascadia Code", 14), height=5, border_width=2, border_color="#525252",\
fg_color="#424242", text_color="White", hover_color="#353535", width=220, border_spacing=0.5)
botao_4.grid(row=12, column=10, pady=10)

# Funcionamento do Programa

tela.mainloop()