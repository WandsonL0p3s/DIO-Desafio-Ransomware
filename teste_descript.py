from cryptography.fernet import Fernet
import os

# carregando chave de criptografia
def load_key():
    with open("chave.key", "rb") as chave_arquivo:
        return chave_arquivo.read()



# descriptografando um arquivo
def decrypt_file(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
        dados_descriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

# listando arquivos alvo 
def listar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome not in ("teste.py") and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

# função principal
def main():
    chave = load_key()
    arquivos = listar_arquivos("teste_files")
    for arquivo in arquivos:
        decrypt_file(arquivo, chave)
    print("Arquivos desencriptados com sucesso.")

if __name__ == "__main__":
    main()
