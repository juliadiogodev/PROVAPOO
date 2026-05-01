from Controllers.guilda_controller import *
from Controllers.missao_controller import *
from Views.guilda_views import *
from Models.arquivoddados import criar_tabelas

criar_tabelas()

while True:
    print("1 - Registrar heroi")
    print("2 - Listar herois")
    print("3 - Criar missao")
    print("4 - Concluir missao")
    print("0 - Sair")

    op = input("Escolha: ")

    if op == "1":
        nome = input("Nome: ")
        classe = input("Classe: ")
        h = registrar_heroi(nome, classe)
        print("Adicionado:", h.resumo())

    elif op == "2":
        exibir_herois(listar_herois())

    elif op == "3":
        titulo = input("Titulo: ")
        descricao = input("Descricao: ")
        xp = int(input("XP: "))
        heroi_id = int(input("ID heroi: "))
        criar_missao(titulo, descricao, xp, heroi_id)

    elif op == "4":
        mid = int(input("ID missao: "))
        m = concluir_missao(mid)
        if m:
            print("Ebaaaa missao concluida!:))")

    elif op == "0":
        break
