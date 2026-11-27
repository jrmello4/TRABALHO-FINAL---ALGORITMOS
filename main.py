import random
import os

PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_TEMAS = os.path.join(PASTA_ATUAL, "temas.txt")
CAMINHO_RANKING = os.path.join(PASTA_ATUAL, "ranking.txt")


def esperar_enter(mensagem):
    while True:
        entrada = input(mensagem)
        if entrada == "":
            break
        print("Pressione apenas Enter.")


def carregar_temas():
    lista_rodadas = []
    with open(CAMINHO_TEMAS, "r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            linha_limpa = linha.strip()
            if linha_limpa != "":
                dados = linha_limpa.split(";")
                if len(dados) < 3:
                    raise ValueError(
                        "Linha " + str(numero_linha) +
                        " de temas.txt deve ter tema, jogo e pelo menos uma palavra."
                    )
                lista_rodadas.append(dados)
    return lista_rodadas


def sortear_rodada(rodadas):
    temas = {}
    for rodada in rodadas:
        tema = rodada[0]
        jogo = rodada[1]
        if tema not in temas:
            temas[tema] = {}
        if jogo not in temas[tema]:
            temas[tema][jogo] = []
        temas[tema][jogo].extend(rodada[2:])

    temas_disponiveis = []
    for tema in temas:
        if len(temas[tema]) >= 3:
            temas_disponiveis.append(tema)

    if len(temas_disponiveis) == 0:
        raise ValueError("São necessários pelo menos 3 jogos distintos no mesmo tema.")

    tema = random.choice(temas_disponiveis)
    jogos_sorteados = random.sample(list(temas[tema].items()), 3)
    palavras = []
    for jogo, opcoes in jogos_sorteados:
        palavras.append(random.choice(opcoes))
    return tema, palavras


def girar_roleta():
    opcoes = [
        100, 200, 300, 400, 500, 600, 800, 1000,
        "PASSA A VEZ", "PERDE TUDO"
    ]
    indice = random.randint(0, len(opcoes) - 1)
    return opcoes[indice]


def criar_matriz_painel(palavras):
    matriz = []
    for i in range(len(palavras)):
        linha = []
        for j in range(len(palavras[i])):
            if palavras[i][j] == " ":
                linha.append(" ")
            else:
                linha.append("_")
        matriz.append(linha)
    return matriz


def contar_total_letras(palavras):
    total = 0
    for i in range(len(palavras)):
        for j in range(len(palavras[i])):
            if palavras[i][j] != " ":
                total += 1
    return total


def contar_letra_recursivo(palavra, letra, indice):
    if indice == len(palavra):
        return 0
    if palavra[indice] == letra:
        return 1 + contar_letra_recursivo(palavra, letra, indice + 1)
    return contar_letra_recursivo(palavra, letra, indice + 1)


def atualizar_painel(palavras, matriz_painel, palavras_completas, letra):
    for i in range(len(palavras)):
        if not palavras_completas[i]:
            for j in range(len(palavras[i])):
                if palavras[i][j] == letra:
                    matriz_painel[i][j] = letra


def revelar_palavra_inteira(palavras, matriz_painel, indice_palavra):
    for j in range(len(palavras[indice_palavra])):
        matriz_painel[indice_palavra][j] = palavras[indice_palavra][j]


def verificar_novas_palavras_completas(matriz_painel, palavras_completas):
    novas = 0
    for i in range(len(matriz_painel)):
        if not palavras_completas[i]:
            tem_oculto = False
            for j in range(len(matriz_painel[i])):
                if matriz_painel[i][j] == "_":
                    tem_oculto = True
                    break
            if not tem_oculto:
                palavras_completas[i] = True
                novas += 1
    return novas


def verificar_painel_completo(matriz_painel):
    for i in range(len(matriz_painel)):
        for j in range(len(matriz_painel[i])):
            if matriz_painel[i][j] == "_":
                return False
    return True


def ordenar_placar_merge_sort(jogadores):
    if len(jogadores) <= 1:
        return jogadores

    meio = len(jogadores) // 2
    esquerda = ordenar_placar_merge_sort(jogadores[:meio])
    direita = ordenar_placar_merge_sort(jogadores[meio:])

    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i][1] >= direita[j][1]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    while i < len(esquerda):
        resultado.append(esquerda[i])
        i += 1

    while j < len(direita):
        resultado.append(direita[j])
        j += 1

    return resultado


def calcular_premio_guloso(valor):
    cedulas = [1000, 500, 200, 100, 50, 20, 10]
    distribuicao = []
    restante = valor

    for i in range(len(cedulas)):
        nota = cedulas[i]
        quantidade = restante // nota
        if quantidade > 0:
            distribuicao.append([nota, quantidade])
            restante = restante % nota

    return distribuicao


def formatar_cedulas(distribuicao):
    if len(distribuicao) == 0:
        return "Nenhuma cédula"
    partes = []
    for i in range(len(distribuicao)):
        nota = distribuicao[i][0]
        qtd = distribuicao[i][1]
        partes.append(str(qtd) + "x R$" + str(nota))
    return ", ".join(partes)


def mostrar_painel(tema, matriz_painel, letras_erradas, jogadores, vez, tentativas_totais, tentativas_minimas):
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 58)
    print("                  Roda a Roda — Games")
    print("=" * 58)
    print("Tema: " + tema)
    print("")

    for i in range(len(matriz_painel)):
        linha_texto = "  " + str(i + 1) + ") "
        for j in range(len(matriz_painel[i])):
            linha_texto += matriz_painel[i][j] + " "
        print(linha_texto)

    print("")
    print("-" * 58)
    if len(letras_erradas) > 0:
        print("Letras erradas: " + ", ".join(letras_erradas))
    else:
        print("Letras erradas: Nenhuma")

    if tentativas_totais >= tentativas_minimas:
        print("Chute de palavra liberado (R$ 1.000 por acerto).")
    else:
        faltam = tentativas_minimas - tentativas_totais
        print(
            "Você pode chutar uma palavra após mais " + str(faltam) +
            " tentativa(s) (" + str(tentativas_totais) + "/" + str(tentativas_minimas) + ")"
        )
    print("-" * 58)

    for i in range(len(jogadores)):
        marcador = ">> " if i == vez else "   "
        print(marcador + jogadores[i][0] + " | R$ " + str(jogadores[i][1]))

    print("=" * 58)


def salvar_placar(jogadores):
    ranking = ordenar_placar_merge_sort(jogadores)
    with open(CAMINHO_RANKING, "a", encoding="utf-8") as arquivo:
        arquivo.write("=== RESULTADO DA PARTIDA ===\n")
        for i in range(len(ranking)):
            nome = ranking[i][0]
            pontos = ranking[i][1]
            cedulas = calcular_premio_guloso(pontos)
            texto_cedulas = formatar_cedulas(cedulas)
            arquivo.write(
                str(i + 1) + "º lugar - " + nome + ": R$ " + str(pontos) +
                " (" + texto_cedulas + ")\n"
            )
        arquivo.write("\n")


def jogar():
    try:
        rodadas = carregar_temas()
        if len(rodadas) == 0:
            print("Arquivo temas.txt vazio.")
            return
        tema, palavras = sortear_rodada(rodadas)
    except ValueError as erro:
        print("Não foi possível iniciar a partida: " + str(erro))
        return

    while True:
        qtd_texto = input("Número de jogadores (1 a 3): ").strip()
        if qtd_texto.isdigit() and 1 <= int(qtd_texto) <= 3:
            qtd = int(qtd_texto)
            break
        print("Digite um número de 1 a 3.")

    jogadores = []
    for i in range(qtd):
        while True:
            nome = input("Nome do jogador " + str(i + 1) + ": ").strip()
            if nome != "":
                jogadores.append([nome, 0])
                break
            print("Digite um nome.")

    matriz_painel = criar_matriz_painel(palavras)
    palavras_completas = [False] * len(palavras)
    total_letras = contar_total_letras(palavras)
    tentativas_minimas = total_letras // 4
    if tentativas_minimas < 3:
        tentativas_minimas = 3

    tentativas_totais = 0
    letras_certas = []
    letras_erradas = []
    vez = random.randint(0, len(jogadores) - 1)

    print("\n" + jogadores[vez][0] + " começa.")
    esperar_enter("Pressione Enter para iniciar a partida...")

    while True:
        mostrar_painel(
            tema, matriz_painel, letras_erradas, jogadores,
            vez, tentativas_totais, tentativas_minimas
        )

        if verificar_painel_completo(matriz_painel):
            print("\nTodas as palavras foram descobertas.")
            break

        print("\nVez de: " + jogadores[vez][0])

        acao = "1"
        if tentativas_totais >= tentativas_minimas:
            print("1 - Girar a roleta e escolher uma letra")
            print("2 - Tentar acertar uma palavra inteira (+R$ 1000)")
            while True:
                acao = input("Escolha 1 ou 2: ").strip()
                if acao == "1" or acao == "2":
                    break
                print("Digite 1 ou 2.")

        if acao == "2":
            disponiveis = []
            for i in range(len(palavras)):
                if not palavras_completas[i]:
                    disponiveis.append(i + 1)

            while True:
                escolha = input(
                    "Qual palavra quer chutar? " + str(disponiveis) + ": "
                ).strip()
                if escolha.isdigit() and int(escolha) in disponiveis:
                    idx_palavra = int(escolha) - 1
                    break
                print("Escolha uma das palavras ainda ocultas.")

            chute = input("Digite a palavra completa: ").strip().upper()
            if chute == palavras[idx_palavra]:
                revelar_palavra_inteira(palavras, matriz_painel, idx_palavra)
                palavras_completas[idx_palavra] = True
                bonus_chute = 1000
                jogadores[vez][1] += bonus_chute
                print(
                    "Você acertou '" + palavras[idx_palavra] +
                    "' e ganhou R$ " + str(bonus_chute) + "!"
                )
            else:
                print("Palavra incorreta. A vez passou.")
                vez = (vez + 1) % len(jogadores)

            esperar_enter("Pressione Enter para continuar...")
            continue

        esperar_enter("Pressione Enter para girar a roleta...")

        resultado = girar_roleta()
        print("Roleta: " + str(resultado))

        if resultado == "PERDE TUDO":
            jogadores[vez][1] = 0
            print(jogadores[vez][0] + " perdeu tudo!")
            vez = (vez + 1) % len(jogadores)
            esperar_enter("Pressione Enter para continuar...")
            continue

        if resultado == "PASSA A VEZ":
            print(jogadores[vez][0] + " passou a vez!")
            vez = (vez + 1) % len(jogadores)
            esperar_enter("Pressione Enter para continuar...")
            continue

        while True:
            letra = input("Digite uma letra: ").strip().upper()
            if len(letra) != 1 or not letra.isalpha():
                print("Digite uma única letra.")
                continue
            if letra in letras_certas or letra in letras_erradas:
                print("Essa letra já foi tentada.")
                continue
            break

        tentativas_totais += 1

        total_ocorrencias = 0
        for i in range(len(palavras)):
            if not palavras_completas[i]:
                total_ocorrencias += contar_letra_recursivo(palavras[i], letra, 0)

        if total_ocorrencias > 0:
            letras_certas.append(letra)
            atualizar_painel(palavras, matriz_painel, palavras_completas, letra)
            ganho = resultado * total_ocorrencias
            jogadores[vez][1] += ganho
            print(
                "Acertou! A letra '" + letra + "' aparece " +
                str(total_ocorrencias) + " vez(es) (+R$ " + str(ganho) + ")."
            )

            novas_completas = verificar_novas_palavras_completas(
                matriz_painel, palavras_completas
            )
            if novas_completas > 0:
                bonus_palavra = novas_completas * 500
                jogadores[vez][1] += bonus_palavra
                print(
                    "Bônus por completar " + str(novas_completas) +
                    " palavra(s) (+R$ " + str(bonus_palavra) + ")!"
                )
        else:
            letras_erradas.append(letra)
            print("A letra '" + letra + "' não aparece nas palavras restantes.")
            vez = (vez + 1) % len(jogadores)

        esperar_enter("Pressione Enter para continuar...")

    ranking = ordenar_placar_merge_sort(jogadores)
    print("\nRanking final")
    for i in range(len(ranking)):
        nome = ranking[i][0]
        pontos = ranking[i][1]
        cedulas = calcular_premio_guloso(pontos)
        print(
            str(i + 1) + "º lugar - " + nome + ": R$ " + str(pontos) +
            " | Cédulas: " + formatar_cedulas(cedulas)
        )

    salvar_placar(jogadores)
    print("\nRanking salvo em ranking.txt.")


if __name__ == "__main__":
    jogar()