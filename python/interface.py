import tkinter as tk

# Função para analisar a descrição
def analisar():
    texto = sintomas.get("1.0", tk.END).strip()

    if texto == "":
        resultado.config(
            text="Por favor, descreva os sintomas da planta."
        )
    else:
        # Espaço reservado para integração com o Prolog
        resultado.config(
            text="Aguardando integração com o Prolog."
        )


# Função para limpar a consulta
def limpar():
    sintomas.delete("1.0", tk.END)
    resultado.config(
        text="Aguardando sua descrição..."
    )


# Janela principal
janela = tk.Tk()
janela.title("PlantCare")
janela.iconbitmap("python/plantcare.ico")
janela.geometry("800x700")
janela.configure(bg="#E8EFE7")


# Cabeçalho
cabecalho = tk.Frame(janela, bg="#91B39B")
cabecalho.pack(fill="x")

titulo = tk.Label(
    cabecalho,
    text="🌱 plantcare.",
    font=("Segoe UI", 32),
    bg="#91B39B",
    fg="#294436"
)
titulo.pack(pady=(25, 0))

descricao = tk.Label(
    cabecalho,
    text="Cuidar começa por entender.",
    font=("Segoe UI", 12),
    bg="#91B39B",
    fg="#294436"
)
descricao.pack(pady=(5, 25))


# Área de descrição dos sintomas
area_sintomas = tk.Frame(janela, bg="#FFFFFF")
area_sintomas.pack(fill="x", padx=40, pady=20)

pergunta = tk.Label(
    area_sintomas,
    text="Como está sua planta?",
    font=("Segoe UI Semibold", 16),
    bg="#FFFFFF",
    fg="#40534A"
)
pergunta.pack(anchor="w", padx=25, pady=(20, 10))


# Campo de texto para o usuário descrever os sintomas
sintomas = tk.Text(
    area_sintomas,
    height=5,
    font=("Segoe UI", 12),
    bg="#F7F8F4",
    fg="#40534A",
    relief="flat",
    padx=12,
    pady=12,
    highlightthickness=1,
    highlightbackground="#C4D5C6",
    highlightcolor="#729D80"
)
sintomas.pack(fill="x", padx=25)


# Exemplo de descrição dos sintomas
exemplo = tk.Label(
    area_sintomas,
    text="Ex.: Folhas amareladas e solo muito úmido.",
    font=("Segoe UI", 10),
    bg="#FFFFFF",
    fg="#536B5D"
)
exemplo.pack(anchor="w", padx=25, pady=8)


# Área dos botões
area_botoes = tk.Frame(area_sintomas, bg="#FFFFFF")
area_botoes.pack(fill="x", padx=25, pady=(5, 20))


# Botão responsável por iniciar a análise
botao = tk.Button(
    area_botoes,
    text="Analisar minha planta",
    font=("Segoe UI Semibold", 12),
    bg="#729D80",
    fg="#172F20",
    activebackground="#628D70",
    relief="flat",
    cursor="hand2",
    command=analisar
)
botao.pack(side="left", fill="x", expand=True, ipady=8)


# Botão responsável por limpar a consulta
botao_limpar = tk.Button(
    area_botoes,
    text="Limpar",
    font=("Segoe UI", 12),
    bg="#D5E3D5",
    fg="#40534A",
    activebackground="#C4D5C6",
    relief="flat",
    cursor="hand2",
    command=limpar
)
botao_limpar.pack(
    side="left",
    padx=(10, 0),
    ipadx=25,
    ipady=8
)


# Área destinada ao diagnóstico e às recomendações
area_resultado = tk.Frame(janela, bg="#FFFFFF")
area_resultado.pack(fill="both", expand=True, padx=40)

titulo_resultado = tk.Label(
    area_resultado,
    text="Resultado da análise",
    font=("Segoe UI Semibold", 14),
    bg="#FFFFFF",
    fg="#40534A"
)
titulo_resultado.pack(anchor="w", padx=25, pady=15)


# Linha divisória da área de resultados
linha = tk.Frame(
    area_resultado,
    bg="#D5E3D5",
    height=1
)
linha.pack(fill="x", padx=25)


# Exibição do resultado da análise
resultado = tk.Label(
    area_resultado,
    text="Aguardando sua descrição...",
    font=("Segoe UI", 12),
    bg="#FFFFFF",
    fg="#40534A",
    wraplength=600,
    justify="left",
    anchor="nw"
)
resultado.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=15
)


# Rodapé da interface
rodape = tk.Label(
    janela,
    text="PlantCare · Projeto acadêmico 2026",
    font=("Segoe UI", 10),
    bg="#E8EFE7",
    fg="#536B5D"
)
rodape.pack(pady=15)


# Mantém a janela aberta
janela.mainloop()