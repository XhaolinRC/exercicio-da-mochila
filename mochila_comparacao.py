"""
Comparação de algoritmos para o Problema da Mochila 0/1.

Algoritmos implementados:
1. Algoritmo Exato, usando Programação Dinâmica
2. First Fit
3. Best Fit
4. Worst Fit
5. Subida de Encosta

Formato esperado do arquivo de entrada:
    quantidade_de_itens,capacidade
    valor,peso
    valor,peso
    valor,peso
    ...

Exemplo de execução:
    python mochila_comparacao.py
"""

import csv
import random
import time
from pathlib import Path


class Item:
    """Representa um item da mochila."""

    def __init__(self, indice, valor, peso):
        self.indice = indice
        self.valor = valor
        self.peso = peso

    def __repr__(self):
        return f"Item(indice={self.indice}, valor={self.valor}, peso={self.peso})"


def ler_arquivo(caminho):
    """Lê o arquivo de entrada no formato: quantidade,capacidade e depois valor,peso."""

    with open(caminho, "r", encoding="utf-8") as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines() if linha.strip()]

    primeira_linha = linhas[0].replace(",", " ").split()

    quantidade_itens = int(primeira_linha[0])
    capacidade = int(primeira_linha[1])

    itens = []

    for indice, linha in enumerate(linhas[1:], start=1):
        dados = linha.replace(",", " ").split()
        valor = int(dados[0])
        peso = int(dados[1])
        itens.append(Item(indice, valor, peso))

    if len(itens) != quantidade_itens:
        raise ValueError("A quantidade de itens lida é diferente da quantidade informada.")

    return capacidade, itens


def calcular_peso_valor(itens, escolhidos):
    """Calcula o peso total e o valor total dos itens escolhidos."""

    peso_total = 0
    valor_total = 0

    for item in itens:
        if item.indice in escolhidos:
            peso_total += item.peso
            valor_total += item.valor

    return peso_total, valor_total


def algoritmo_exato(capacidade, itens):
    """
    Resolve o problema da mochila usando Programação Dinâmica.

    Esse método é exato porque garante a melhor solução possível.
    Ele monta uma tabela em que cada posição guarda o melhor valor possível
    considerando uma quantidade de itens e uma capacidade disponível.
    """

    n = len(itens)

    tabela = [[0 for _ in range(capacidade + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = itens[i - 1]

        for peso_atual in range(capacidade + 1):
            if item.peso <= peso_atual:
                valor_incluindo = item.valor + tabela[i - 1][peso_atual - item.peso]
                valor_sem_incluir = tabela[i - 1][peso_atual]
                tabela[i][peso_atual] = max(valor_incluindo, valor_sem_incluir)
            else:
                tabela[i][peso_atual] = tabela[i - 1][peso_atual]

    escolhidos = []
    peso_atual = capacidade

    for i in range(n, 0, -1):
        if tabela[i][peso_atual] != tabela[i - 1][peso_atual]:
            item = itens[i - 1]
            escolhidos.append(item.indice)
            peso_atual -= item.peso

    escolhidos.reverse()

    return escolhidos


def first_fit(capacidade, itens):
    """
    Heurística First Fit.

    Percorre os itens na ordem do arquivo.
    Se o item couber na mochila, ele é colocado.
    """

    escolhidos = []
    peso_atual = 0

    for item in itens:
        if peso_atual + item.peso <= capacidade:
            escolhidos.append(item.indice)
            peso_atual += item.peso

    return escolhidos


def best_fit(capacidade, itens):
    """
    Heurística Best Fit.

    A cada etapa, escolhe o item que deixa a menor sobra de capacidade.
    Na prática, tenta preencher a mochila da forma mais justa possível.
    """

    escolhidos = []
    disponiveis = itens.copy()
    peso_atual = 0

    while True:
        melhor_item = None
        menor_sobra = None

        for item in disponiveis:
            if peso_atual + item.peso <= capacidade:
                sobra = capacidade - (peso_atual + item.peso)

                if menor_sobra is None or sobra < menor_sobra:
                    menor_sobra = sobra
                    melhor_item = item

        if melhor_item is None:
            break

        escolhidos.append(melhor_item.indice)
        peso_atual += melhor_item.peso
        disponiveis.remove(melhor_item)

    return escolhidos


def worst_fit(capacidade, itens):
    """
    Heurística Worst Fit.

    A cada etapa, escolhe o item que deixa a maior sobra de capacidade.
    Esse método tende a escolher itens mais leves primeiro.
    """

    escolhidos = []
    disponiveis = itens.copy()
    peso_atual = 0

    while True:
        pior_item = None
        maior_sobra = None

        for item in disponiveis:
            if peso_atual + item.peso <= capacidade:
                sobra = capacidade - (peso_atual + item.peso)

                if maior_sobra is None or sobra > maior_sobra:
                    maior_sobra = sobra
                    pior_item = item

        if pior_item is None:
            break

        escolhidos.append(pior_item.indice)
        peso_atual += pior_item.peso
        disponiveis.remove(pior_item)

    return escolhidos


def subida_de_encosta(capacidade, itens, tentativas=100, seed=42):
    """
    Busca local por Subida de Encosta.

    O algoritmo cria soluções iniciais aleatórias e tenta melhorá-las.
    As melhorias são feitas por dois movimentos:
    1. adicionar um item que ainda cabe;
    2. trocar um item escolhido por outro fora da solução.
    """

    random.seed(seed)
    mapa_itens = {item.indice: item for item in itens}

    melhor_solucao = set()
    melhor_valor = 0

    for _ in range(tentativas):
        solucao = set()
        peso_atual = 0

        itens_embaralhados = itens.copy()
        random.shuffle(itens_embaralhados)

        for item in itens_embaralhados:
            if peso_atual + item.peso <= capacidade:
                solucao.add(item.indice)
                peso_atual += item.peso

        melhorou = True

        while melhorou:
            melhorou = False
            peso_atual_solucao, valor_atual_solucao = calcular_peso_valor(itens, solucao)

            melhor_vizinha = set(solucao)
            melhor_valor_vizinha = valor_atual_solucao

            # Movimento 1: tenta adicionar itens que estão fora da solução.
            for item_fora in itens:
                if item_fora.indice not in solucao:
                    nova_solucao = set(solucao)
                    nova_solucao.add(item_fora.indice)

                    peso_novo, valor_novo = calcular_peso_valor(itens, nova_solucao)

                    if peso_novo <= capacidade and valor_novo > melhor_valor_vizinha:
                        melhor_vizinha = nova_solucao
                        melhor_valor_vizinha = valor_novo
                        melhorou = True

            # Movimento 2: tenta trocar um item escolhido por outro que está fora.
            for item_dentro in list(solucao):
                for item_fora in itens:
                    if item_fora.indice not in solucao:
                        nova_solucao = set(solucao)
                        nova_solucao.remove(item_dentro)
                        nova_solucao.add(item_fora.indice)

                        peso_novo, valor_novo = calcular_peso_valor(itens, nova_solucao)

                        if peso_novo <= capacidade and valor_novo > melhor_valor_vizinha:
                            melhor_vizinha = nova_solucao
                            melhor_valor_vizinha = valor_novo
                            melhorou = True

            solucao = melhor_vizinha

        peso_final, valor_final = calcular_peso_valor(itens, solucao)

        if valor_final > melhor_valor:
            melhor_valor = valor_final
            melhor_solucao = set(solucao)

    return sorted(melhor_solucao)


def executar_metodo(nome, funcao, capacidade, itens):
    """Executa um método, mede tempo e retorna os dados do resultado."""

    inicio = time.perf_counter()
    escolhidos = funcao(capacidade, itens)
    fim = time.perf_counter()

    peso, valor = calcular_peso_valor(itens, escolhidos)

    return {
        "nome": nome,
        "valor": valor,
        "peso": peso,
        "itens": escolhidos,
        "tempo": fim - inicio,
    }


def salvar_resultados_csv(resultados, valor_otimo, caminho_saida):
    """Salva os resultados em um arquivo CSV."""

    with open(caminho_saida, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")

        escritor.writerow([
            "Algoritmo",
            "Valor total",
            "Peso total",
            "Itens escolhidos",
            "Tempo de execucao em segundos",
            "Gap percentual"
        ])

        for resultado in resultados:
            gap = ((valor_otimo - resultado["valor"]) / valor_otimo) * 100

            escritor.writerow([
                resultado["nome"],
                resultado["valor"],
                resultado["peso"],
                " ".join(str(i) for i in resultado["itens"]),
                f"{resultado['tempo']:.8f}",
                f"{gap:.2f}%"
            ])


def imprimir_resultados(resultados, valor_otimo, capacidade):
    """Mostra os resultados no terminal."""

    print("RESULTADOS DO PROBLEMA DA MOCHILA")
    print("=" * 80)
    print(f"Capacidade da mochila: {capacidade}")
    print("=" * 80)

    for resultado in resultados:
        gap = ((valor_otimo - resultado["valor"]) / valor_otimo) * 100

        print(f"Algoritmo: {resultado['nome']}")
        print(f"Valor total: {resultado['valor']}")
        print(f"Peso total: {resultado['peso']}")
        print(f"Itens escolhidos: {resultado['itens']}")
        print(f"Tempo de execução: {resultado['tempo']:.8f} segundos")
        print(f"Gap em relação ao ótimo: {gap:.2f}%")
        print("-" * 80)


def main():
    caminho_entrada = Path("dados") / "f1_l-d_kp_10_269"
    caminho_saida = "resultados_mochila.csv"

    capacidade, itens = ler_arquivo(caminho_entrada)

    resultados = [
        executar_metodo("Algoritmo Exato", algoritmo_exato, capacidade, itens),
        executar_metodo("First Fit", first_fit, capacidade, itens),
        executar_metodo("Best Fit", best_fit, capacidade, itens),
        executar_metodo("Worst Fit", worst_fit, capacidade, itens),
        executar_metodo("Subida de Encosta", subida_de_encosta, capacidade, itens),
    ]

    valor_otimo = resultados[0]["valor"]

    imprimir_resultados(resultados, valor_otimo, capacidade)
    salvar_resultados_csv(resultados, valor_otimo, caminho_saida)

    print(f"Arquivo CSV gerado: {caminho_saida}")


if __name__ == "__main__":
    main()
