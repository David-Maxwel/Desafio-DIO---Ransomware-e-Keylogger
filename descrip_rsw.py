from cryptography.fernet import Fernet
from pathlib import Path
import os

KEY_FILE = Path("minha_chave.key")
pasta_arquivos = Path("Test_files")
ENCRYPTED_FILE = Path("Test_files") / "senhas.txt"

def carregar_chave():
    if not KEY_FILE.exists():
        raise FileNotFoundError(f"Arquivo de chave não encontrado: {KEY_FILE}")
    return KEY_FILE.read_bytes()

def descriptografar_arquivo(caminho_encriptado: Path, caminho_saida: Path, key: bytes):
    f = Fernet(key)
    dados_encriptados = Path(caminho_encriptado).read_bytes()
    dados = f.decrypt(dados_encriptados)
    Path(caminho_saida).write_bytes(dados)

if __name__ == "__main__":
    # 1) Preparar arquivo de exemplo (apenas se não existir)
    if not pasta_arquivos.exists():
        print(f"Pasta {pasta_arquivos} não encontrada!")

    # 2) Gerar chave (ou carregar se já existir)
    if not KEY_FILE.exists():
        print(f"Chave {KEY_FILE} não encontrada.")
    else:
        key = carregar_chave()
        print(f"Chave carregada de {KEY_FILE}")


    #4) Descriptografar para verificar reversibilidade
    for arquivo in os.listdir(pasta_arquivos):
        if arquivo != "ransoware.py" and arquivo != "descrip_rsw.py" and arquivo != "minha_chave.key":
            camArquivo = str(pasta_arquivos) + "/" + arquivo    
            descriptografar_arquivo(camArquivo, camArquivo, key)
            print(f"Arquivo restaurado -> {arquivo}")
