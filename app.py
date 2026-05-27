#!/bin/env python3

import customtkinter as ctk
from funcs import *
#
# =============================
# ==   Server Box App 2026   ==
# =============================
#
# App para gerenciamento do Server Box
#
# Feito Por EnergatoDev
#
# github.com/energatodev


ctk.set_appearance_mode("Dark")

app = ctk.CTk()

# app.iconbitmap('./Icone_serverApp.ico')
app.title("Server Box App 2026")
app.geometry("500x360")

frame_app = ctk.CTkFrame(
    app,
    border_width=5,
    border_color="green",
    fg_color=("gray90", "gray10"),  # Cor de fundo interna
)
frame_app.pack(fill="both", expand=True, padx=5, pady=5)

title = ctk.CTkLabel(
    frame_app,
    text="Server Box App",
    text_color="#a246d4",
    font=("Monospace", 30),
)
title.pack(pady=20)

frame_btn = ctk.CTkFrame(
    frame_app,
    width=200,
    height=200,
    border_width=5,
    border_color="green",
    fg_color="gray20",
)
frame_btn.pack(fill="both", expand=True, padx=50, pady=70)

start_btn = ctk.CTkButton(
    frame_btn,
    text="Iniciar",
    font=("Monospace", 20),
    fg_color="#22b01a",
    width=60,
    border_width=3,
    border_color="green",
    hover=True,
    hover_color="#1b8c15",
    command=StartServer(),
)
start_btn.grid(row=0, column=0, padx=20, pady=20)


link_btn = ctk.CTkButton(
    frame_btn,
    text="Link",
    font=("Monospace", 20),
    width=60,
    border_width=3,
    border_color="green",
    hover=True,
    # command="GetLink",
)
link_btn.grid(row=0, column=1, padx=40, pady=20)

stop_btn = ctk.CTkButton(
    frame_btn,
    text="Parar",
    font=("Monospace", 20),
    fg_color="#f24646",
    width=60,
    border_width=3,
    border_color="green",
    hover=True,
    hover_color="#d11f1f",
    command=StopServer(),
)
stop_btn.grid(row=0, column=2, padx=20, pady=20)

exit_btn = ctk.CTkButton(
    frame_btn,
    text="Sair",
    font=("Monospace", 20),
    fg_color="#d11f1f",
    width=60,
    border_width=3,
    border_color="green",
    hover=True,
    hover_color="#f24646",
    command=ExitApp(),
)
exit_btn.grid(row=1, column=1, padx=20, pady=10)


app.mainloop()
