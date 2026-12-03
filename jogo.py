import time as t 
import random


def pontinhos():
    inicio = t.time()
    while t.time() - inicio < 2:
        print(".", end="", flush=True)
        t.sleep(0.6)


        

class Personagem:
    def __init__(self, nome):
        self.nome = nome
        self.vida = 100
        self.ataque = 20
        self.defesa = 10

    def Forca_extra(self):
        r = random.randint(1, 2)
        if r == 1:
            print("Parabens voce conseguiu um extra de forca")
            self.ataque = self.ataque + 50
        else:
            print("")

class Guerreiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome)
        self.vida = 150
        self.ataque = 30
        self.defesa = 20

    def atacar(self, inimigo):
            inimigo.vida -= self.ataque

    def ataque_pesado(self, inimigo):
        self.ataque = self.ataque * 2
        inimigo.vida -= self.ataque
        print("ATAQUE PESADO")
        pontinhos()

class Mago(Personagem):
    def __init__(self, nome):
        super().__init__(nome)
        self.vida = 80
        self.ataque = 40
        self.defesa = 5
        self.mana = 100

    def atacar(self, inimigo):
        inimigo.vida -= self.ataque

    def Usar_magia(self):
        if self.mana >= 30:
            self.mana -= 30
            self.ataque += 50
        else:
            print("Voce tem pouca mana")

class Inimigo():
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def atacar(self, personagem):
        personagem.vida -= self.ataque

    def receber_dano(self, valor, personagem):
        valor = personagem.ataque
        self.vida -= valor
    
    def vivo(self, valor):
        self.vida = valor

        if valor > 0:
            print("ainda da pra lutar")
        elif valor == 0:
            print(pontinhos, "BUCHAAAA")
        elif valor < 0:
            valor = 0

#SELEÇÃO DAS INSTANCIAS DO IF, ELIF

#escolha do guerreiro
def escolheu_guerreiro(n):
    g = Guerreiro(n)
    print("1 - Atacar \n 2 - Golpe pesado \n 0 - Fugir")
    i = int(input(">"))
    if i == 1:
        g.atacar(enemy)
        print(f"voce atacou {enemy.nome} \n Vida inimiga: {enemy.vida}")
    elif i == 2:
        g.ataque_pesado(enemy)
        print("voce lançou um golpe pesado")
        print(f"Vida inimiga: {enemy.vida}")

#escolha do mago
def escolheu_mago(n):
    m = Mago(n)
    print(" 1 - Atacar \n 2 - usar magia \n 0 - Fugir")
    k = int(input(">"))
    if k == 1:
        m.atacar(enemy)
        print(f"voce atacou {enemy.nome}")
        print(f"Vida inimiga: {enemy.vida}")
    elif k == 2:
        m.Usar_magia()
        print("voce lançou magia")
        print(f"Vida inimiga: {enemy.vida}")
        
    

#escolha de personagens para a luta contrao INIMIGO
def escolha():

    print("\033[1;31m''ESCOLHA''\033[0m \n", "1: GUERREIRO \n", "2: MAGO")
    r = int(input(">"))
    
    #caso do guerreiro
    if r == 1:
        print("\033[1;34m' 'Voce escolheu o guerreiro \033[0m")
        escolheu_guerreiro(nome)

    #caso do mago
    elif r == 2:
        print("\033[1;34m''Voce escolheu o mago \033[0m")
        escolheu_mago(nome)


enemy = Inimigo("GLOBIN", 50, 20)
nome = input("De um nome ao seu personagem: \n")
p = Personagem(nome)


while True:
    print("=========ARENA DOS CAMPEÕES=========")

    print(f"Jogador: {nome}")
    print(f"Vida: {p.vida}")
    
    escolha()