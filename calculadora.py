
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()

janela.title("Minha Calculadora")
janela.geometry("450x750")
janela.resizable(False, False)

janela.configure(fg_color="#091321")

painel = ctk.CTkFrame(
    janela,
    width=370,
    height=700,
    fg_color="#142238",
    corner_radius=25,
    border_width=1,
    border_color="#263F60"
)

painel.pack(pady=25, padx=25)
painel.pack_propagate(False)

titulo = ctk.CTkLabel(
    painel,
    text="CALCULADORA",
    font=("Arial", 27, "bold"),
    text_color="#45A5FF"
)

titulo.pack(pady=(25, 5))

subtitulo = ctk.CTkLabel(
    painel,
    text="Realize seus cálculos facilmente",
    font=("Arial", 13),
    text_color="#91A8C4"
)

subtitulo.pack(pady=(0, 25))

entrada_frame = ctk.CTkFrame(
    painel,
    fg_color="transparent"
)

entrada_frame.pack(pady=5)

campo1 = ctk.CTkEntry(
    entrada_frame,
    placeholder_text="Primeiro número",
    width=290,
    height=48,
    corner_radius=12,
    border_color="#2583E8",
    fg_color="#0B1728",
    font=("Arial", 15)
)

campo1.pack(pady=8)

campo2 = ctk.CTkEntry(
    entrada_frame,
    placeholder_text="Segundo número",
    width=290,
    height=48,
    corner_radius=12,
    border_color="#2583E8",
    fg_color="#0B1728",
    font=("Arial", 15)
)

campo2.pack(pady=8)


def calcular(operacao):
    try:
        numero1 = float(campo1.get())
        numero2 = float(campo2.get())

        if operacao == "somar":
            resultado = numero1 + numero2

        elif operacao == "subtrair":
            resultado = numero1 - numero2

        elif operacao == "multiplicar":
            resultado = numero1 * numero2

        elif operacao == "dividir":
            if numero2 == 0:
                resultado_texto.configure(
                    text="Não é possível dividir por zero!",
                    text_color="#FF6B6B"
                )
                return

            resultado = numero1 / numero2

        resultado_texto.configure(
            text=f"Resultado: {resultado:g}",
            text_color="#45A5FF"
        )

    except ValueError:
        resultado_texto.configure(
            text="Digite números válidos!",
            text_color="#FF6B6B"
        )


def limpar():
    campo1.delete(0, "end")
    campo2.delete(0, "end")

    resultado_texto.configure(
        text="Resultado:",
        text_color="#45A5FF"
    )


def trocar_numeros():
    numero1 = campo1.get()
    numero2 = campo2.get()

    campo1.delete(0, "end")
    campo2.delete(0, "end")

    campo1.insert(0, numero2)
    campo2.insert(0, numero1)


operacoes = ctk.CTkFrame(
    painel,
    fg_color="transparent"
)

operacoes.pack(pady=15)

botao_somar = ctk.CTkButton(
    operacoes,
    text="+  SOMAR",
    command=lambda: calcular("somar"),
    width=135,
    height=48,
    fg_color="#1769AA",
    hover_color="#2583E8",
    corner_radius=12,
    font=("Arial", 14, "bold")
)

botao_somar.grid(row=0, column=0, padx=6, pady=7)

botao_subtrair = ctk.CTkButton(
    operacoes,
    text="−  SUBTRAIR",
    command=lambda: calcular("subtrair"),
    width=135,
    height=48,
    fg_color="#1769AA",
    hover_color="#2583E8",
    corner_radius=12,
    font=("Arial", 14, "bold")
)

botao_subtrair.grid(row=0, column=1, padx=6, pady=7)

botao_multiplicar = ctk.CTkButton(
    operacoes,
    text="×  MULTIPLICAR",
    command=lambda: calcular("multiplicar"),
    width=135,
    height=48,
    fg_color="#1769AA",
    hover_color="#2583E8",
    corner_radius=12,
    font=("Arial", 13, "bold")
)

botao_multiplicar.grid(row=1, column=0, padx=6, pady=7)

botao_dividir = ctk.CTkButton(
    operacoes,
    text="÷  DIVIDIR",
    command=lambda: calcular("dividir"),
    width=135,
    height=48,
    fg_color="#1769AA",
    hover_color="#2583E8",
    corner_radius=12,
    font=("Arial", 14, "bold")
)

botao_dividir.grid(row=1, column=1, padx=6, pady=7)

resultado_texto = ctk.CTkLabel(
    painel,
    text="Resultado:",
    width=290,
    height=65,
    fg_color="#0B1728",
    text_color="#45A5FF",
    corner_radius=15,
    font=("Arial", 20, "bold")
)

resultado_texto.pack(pady=15)

acoes = ctk.CTkFrame(
    painel,
    fg_color="transparent"
)

acoes.pack(pady=5)

botao_limpar = ctk.CTkButton(
    acoes,
    text="LIMPAR",
    command=limpar,
    width=135,
    height=43,
    fg_color="#B3261E",
    hover_color="#E53935",
    corner_radius=12,
    font=("Arial", 13, "bold")
)

botao_limpar.grid(row=0, column=0, padx=6)

botao_trocar = ctk.CTkButton(
    acoes,
    text="TROCAR",
    command=trocar_numeros,
    width=135,
    height=43,
    fg_color="#263F60",
    hover_color="#365B83",
    corner_radius=12,
    font=("Arial", 13, "bold")
)

botao_trocar.grid(row=0, column=1, padx=6)

rodape = ctk.CTkLabel(
    painel,
    text="MINHA CALCULADORA  •  BLUE EDITION",
    font=("Arial", 10, "bold"),
    text_color="#617C9D"
)

rodape.pack(side="bottom", pady=18)

janela.mainloop()
