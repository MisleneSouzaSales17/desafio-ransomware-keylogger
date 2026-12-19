from pathlib import Path
from cryptography.fernet import Fernet

PASTA = Path(__file__).resolve().parent / "arquivos_teste"

def criar_arquivos():
    PASTA.mkdir(exist_ok=True)

    arquivos = {
        "documento.txt": "Documento fictício de teste.",
        "senha_teste.txt": "Senha fictícia: exemplo123",
        "informacoes.txt": "Informações para laboratório."
    }

    for nome, conteudo in arquivos.items():
        caminho = PASTA / nome

        if not caminho.exists():
            caminho.write_text(conteudo, encoding="utf-8")

    print("Arquivos de teste criados!")


def criptografar():
    chave = Fernet.generate_key()
    criptografia = Fernet(chave)

    for nome in [
        "documento.txt",
        "senha_teste.txt",
        "informacoes.txt"
    ]:
        caminho = PASTA / nome

        if caminho.exists():
            dados = caminho.read_bytes()
            caminho.write_bytes(criptografia.encrypt(dados))

    print("\nSIMULAÇÃO DE RANSOMWARE")
    print("Os arquivos de teste foram criptografados.")
    print("Mensagem simulada de resgate:")
    print("Seus arquivos estão bloqueados!")
    print("Esta é apenas uma simulação educacional.")

    return criptografia


def descriptografar(criptografia):
    for nome in [
        "documento.txt",
        "senha_teste.txt",
        "informacoes.txt"
    ]:
        caminho = PASTA / nome

        if caminho.exists():
            dados = caminho.read_bytes()
            caminho.write_bytes(criptografia.decrypt(dados))

    print("\nArquivos recuperados com sucesso!")


criar_arquivos()

input("\nPressione ENTER para criptografar...")
chave_simulacao = criptografar()

input("\nPressione ENTER para recuperar os arquivos...")
descriptografar(chave_simulacao)