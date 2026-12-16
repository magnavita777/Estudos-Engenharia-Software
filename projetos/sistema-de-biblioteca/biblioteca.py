"""
Sistema de Gerenciamento de Livros

Aplicação de terminal para cadastro, listagem e busca de livros,
com gráfico de exemplares por gênero (Matplotlib).
"""

import matplotlib.pyplot as plt


class Livro:
    """Representa um livro do acervo."""

    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade


livros = []


def cadastrar_livro():
    print("\n--- Cadastro de Novo Livro ---")
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    genero = input("Digite o gênero do livro: ")

    while True:
        try:
            quantidade = int(input("Digite a quantidade disponível: "))
            break
        except ValueError:
            print("Por favor, digite um número inteiro válido para a quantidade.")

    livros.append(Livro(titulo, autor, genero, quantidade))
    print(f"\nLivro '{titulo}' cadastrado com sucesso!")


def listar_livros():
    if not livros:
        print("\nNenhum livro cadastrado ainda.")
        return

    print("\n--- Lista de Livros Disponíveis ---")
    for livro in livros:
        print(
            f"Título: {livro.titulo} | Autor: {livro.autor} | "
            f"Gênero: {livro.genero} | Quantidade: {livro.quantidade}"
        )


def buscar_livro():
    titulo_busca = input("\nDigite o título do livro que deseja buscar: ")
    for livro in livros:
        if livro.titulo.lower() == titulo_busca.lower():
            print(
                f"\nLivro encontrado: {livro.titulo} - {livro.autor} "
                f"({livro.genero}) - {livro.quantidade} unidades disponíveis"
            )
            return livro

    print(f"\nLivro '{titulo_busca}' não encontrado no acervo.")
    return None


def gerar_grafico_generos():
    """Gráfico de barras com a soma de exemplares por gênero."""
    if not livros:
        print("\nNenhum livro cadastrado para gerar o gráfico.")
        return

    quantidade_por_genero = {}
    for livro in livros:
        quantidade_por_genero[livro.genero] = (
            quantidade_por_genero.get(livro.genero, 0) + livro.quantidade
        )

    plt.figure(figsize=(8, 5))
    plt.bar(quantidade_por_genero.keys(), quantidade_por_genero.values(), color="skyblue")
    plt.title("Quantidade de Livros por Gênero")
    plt.xlabel("Gênero")
    plt.ylabel("Quantidade de Livros")
    plt.tight_layout()
    plt.show()


def menu():
    while True:
        print("\n===== SISTEMA DE GERENCIAMENTO DE LIVROS =====")
        print("1 - Cadastrar novo livro")
        print("2 - Listar todos os livros")
        print("3 - Buscar livro pelo título")
        print("4 - Gerar gráfico de livros por gênero")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            buscar_livro()
        elif opcao == "4":
            gerar_grafico_generos()
        elif opcao == "5":
            print("\nEncerrando o sistema. Até logo!")
            break
        else:
            print("\nOpção inválida! Escolha um número de 1 a 5.")


if __name__ == "__main__":
    menu()
