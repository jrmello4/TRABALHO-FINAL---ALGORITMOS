def carregar_temas():
    lista_rodadas = []
    with open("temas.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            dados = linha.strip().split(";")
            lista_rodadas.append(dados)
            print(linha)
    return lista_rodadas
def girar_roleta():
    pass
def mostrar_painel():
    pass
def salvar_placar():
    pass
def jogar():
    pass

print(carregar_temas())