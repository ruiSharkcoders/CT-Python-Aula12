import mecanicas
from random import randint
from time import sleep

# Estado Inicial
hp_mago = 50
mana_mago = 30
hp_monstro = 60

print("🔥 BEM-VINDO AO TORNEIO DE MAGOS 🔥")
sleep(1)

while hp_mago > 0 and hp_monstro > 0:
    # Mostra o Status
    print(f"\n🧙 MAGO: {hp_mago}/50 HP | ✨ MANA: {mana_mago}/30")
    print(f"👾 MONSTRO: {hp_monstro}/60 HP")
    
    mecanicas.menu_combate()
    opcao = input("O que vais fazer? ")

    # Lógica do Jogador
    if opcao == "1":
        if mana_mago >= 5:
            print("✨ A conjurar feitiço", end="", flush=True)
            for _ in range(3):
                sleep(0.4)
                print(".", end="", flush=True)
            
            dano = mecanicas.calcular_dano(randint(15, 25), 5)
            hp_monstro -= dano
            mana_mago -= 5
            print(f"\n💥 SUCESSO! O monstro sofreu {dano} de dano!")
        else:
            print("\n❌ Sem mana suficiente!")
            continue

    elif opcao == "2":
        if mana_mago >= 10:
            hp_mago = mecanicas.usar_pocao(hp_mago)
            mana_mago -= 10
            print(f"\n🧪 Bebeste a poção! Vida atual: {hp_mago} HP.")
        else:
            print("\n❌ Sem mana para curar!")
            continue

    elif opcao == "3":
        print("\n🏳️ Fugiste como um cobarde! Fim de jogo.")
        break
    else:
        print("\n⚠️ Opção inválida!")
        continue

    # Turno do Monstro
    if hp_monstro > 0:
        print("\n👾 Turno do Monstro...")
        sleep(1)
        dano_m = mecanicas.calcular_dano(randint(10, 18), 3)
        hp_mago -= dano_m
        print(f"👹 O Monstro atacou! Perdeste {dano_m} de HP.")

# Verificação de Vencedor
print("\n" + "X"*30)
if hp_monstro <= 0:
    print("🏆 VITÓRIA! O Monstro foi derrotado!")
elif hp_mago <= 0:
    print("💀 DERROTA... Foste vencido pelo Monstro.")
print("X"*30)