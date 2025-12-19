"""Enunciado: Crie um simulador de luta entre o utilizador (USER) e o computador (PC). 
O programa deve:

Definir a vida inicial de ambos em 15 pontos de HP.

Criar funções específicas para a introdução da luta e para os golpes de cada lutador.

Usar um ciclo contínuo onde, em cada jogada, a força do soco
 é sorteada aleatoriamente entre 1 e 5.

Atualizar a vida do adversário após cada golpe e exibir o HP restante.

Terminar a luta assim que o HP de um dos lutadores for inferior a 1, declarando o vencedor.

Resposta Esperada (Exemplo): Bem Vindos Sras e Srs a luta do século 
Lutador PC com 15 de HP 
Lutador USER com 15 de HP
FIGHT!

Soco do USER com 4 de força PC está com 11 de HP 
---------------------------------------------
Soco do PC com 2 de força User está com 13 de HP 
---------------------------------------------

... 

A luta terminou e o USER foi vencedor"""


















from random import randint
from time import sleep

# Variáveis de vida
hp_pc = 15
hp_user = 15

def mostrar_intro():
    print("Bem Vindos à luta do século!")
    print(f"Lutador PC: {hp_pc} HP")
    print(f"Lutador USER: {hp_user} HP")
    print("\nFIGHT!\n")
    sleep(1)

def ataque_user(forca):
    global hp_pc
    print(f"Soco do USER! Força: {forca}")
    hp_pc -= forca
    print(f"PC fica com {hp_pc} de HP.")
    print("-" * 40)

def ataque_pc(forca):
    global hp_user
    print(f"Soco do PC! Força: {forca}")
    hp_user -= forca
    print(f"USER fica com {hp_user} de HP.")
    print("-" * 40)

# Início do programa
mostrar_intro()

while True:
    # 1. Ataque do Utilizador
    dano_user = randint(1, 5)
    ataque_user(dano_user)
    sleep(1) # Pausa curta para leitura
    
    if hp_pc <= 0:
        print("A luta terminou! O USER foi o vencedor!")
        break

    # 2. Ataque do PC
    dano_pc = randint(1, 5)
    ataque_pc(dano_pc)
    sleep(1) # Pausa curta para leitura
    
    if hp_user <= 0:
        print("A luta terminou! O PC foi o vencedor!")
        break

print("Obrigado por assistir!")