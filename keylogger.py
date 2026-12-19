import tkinter as tk
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "arquivos_teste"
PASTA.mkdir(exist_ok=True)

ARQUIVO = PASTA / "registro_teclas.txt"


def registrar_tecla(event):
    tecla = event.keysym

    with ARQUIVO.open("a", encoding="utf-8") as arquivo:
        arquivo.write(tecla + "\n")


def simular_envio():
    destino = PASTA / "relatorio_envio_simulado.txt"

    if ARQUIVO.exists():
        conteudo = ARQUIVO.read_text(encoding="utf-8")
    else:
        conteudo = "Nenhuma tecla registrada."

    destino.write_text(
        "SIMULAÇÃO LOCAL DE ENVIO\n\n" + conteudo,
        encoding="utf-8"
    )

    status.config(text="Relatório de envio simulado criado!")


janela = tk.Tk()
janela.title("Laboratório Educacional de Keylogger")
janela.geometry("500x300")

titulo = tk.Label(
    janela,
    text="Simulador de captura de teclas",
    font=("Arial", 14)
)

titulo.pack(pady=15)

aviso = tk.Label(
    janela,
    text="Somente as teclas digitadas na caixa abaixo serão registradas."
)

aviso.pack(pady=5)

entrada = tk.Text(janela, height=5, width=45)
entrada.pack(pady=10)

entrada.bind("<KeyPress>", registrar_tecla)

botao = tk.Button(
    janela,
    text="Simular envio de registros",
    command=simular_envio
)

botao.pack(pady=10)

status = tk.Label(janela, text="")
status.pack()

janela.mainloop()