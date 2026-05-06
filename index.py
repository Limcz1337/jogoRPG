import random
import time

#jogador
jogador = {
    "nome": "",
    "classe": "",
    "vida": 100,
    "vida_max": 100,
    "ataque": 10,
    "ouro": 50,
    "inventario": [],
    "vitorias": 0
}

# inimigos
inimigos = [
    {"nome": "goblin", "vida": 30, "ataque": 5, "ouro": 20},
    {"nome": "orc", "vida": 50, "ataque": 8, "ouro": 50},
    {"nome": "lobisomen", "vida": 100, "ataque": 20, "ouro": 100},
    {"nome": "ladrao", "vida": 50, "ataque": 30, "ouro": 200},
]

boss = {
    "nome": "litch king",
    "vida": 500,
    "ataque": 85,
    "ouro": 10000,
}   
chefe = {
    "nome": "dragao",
    "vida": 300,
    "ataque": 65,
    "ouro": 3000,


}
#visual
def barra_vida(atual, maxima):
    tamanho = 20
    proporcao = atual / maxima
    cheio = int(proporcao * tamanho)
    return "█" * cheio + "-" * (tamanho - cheio)

def limpar():
    print("\n" * 3)

 # criaçao de personagem
def criar_personagem():
    jogador["nome"] = input("Nome do heroi:")     
    
    print("\nEscolha uma classe: ")
    print("1 - Guerreiro (mais vida)")
    print("2 - mago (mais dano)")
    print("3 - arqueiro (doença sexual)")
    
    escolha = input("Escolha: ")
    
    if escolha == "1":
        jogador["classe"] = "guerreiro"
        jogador["vida"] = 120
        jogador["vida_max"] = 120
        jogador["ataque"] = 8

    elif escolha == "2":
        jogador["classe"] = "Mago"
        jogador["vida"] = 80
        jogador["vida_max"] = 80
        jogador["ataque"] = 15

    else:
        jogador["classe"] = "Arqueiro"
        jogador["vida"] = 100
        jogador["vida_max"] = 100
        jogador["ataque"] = 10 





