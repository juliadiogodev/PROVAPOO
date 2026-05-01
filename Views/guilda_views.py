from Models.heroi import Heroi
from Models.missao import Missao

def exibir_herois(lista):
    print("HEROIS:")
    for h in lista:
        print(h.resumo())


def exibir_missao(m):
    print(f"Missao: {m.resumo()}")


def erro(msg):
    print("[BUGOU]", msg)