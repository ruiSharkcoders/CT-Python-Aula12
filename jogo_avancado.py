import mecanicas_avancado
from random import randint
from time import sleep

# Atributos que podem mudar com o nível
hp_max = 50
hp_mago = 50
mana_mago = 30
nivel = 1

# Inimigo
hp_monstro = 60

print(f"🔥 TORNEIO DE MAGOS - NÍVEL {nivel} 🔥")

while hp_mago > 0 and hp_monstro > 0:
    print(f"\n🧙 MAGO (Nível {nivel}): {hp_mago}/{hp_max} HP | ✨ MANA: {mana_mago}")
    print(f"👾 MONSTRO: {hp_monstro} HP")
    
    mecanicas_avancado.menu_combate()
    opcao = input("Escolha: ")

    if opcao == "1":
        if mana_mago >= 5:
            print("✨ A conjurar feitiço", end="", flush=True)
            for _ in range(3):
                sleep(0.3)
                print(".", end="", flush=True)
            
            dano = mecanicas_avancado.calcular_dano(randint(12, 20), 5)
            hp_monstro -= dano
            mana_mago -= 5
            print(f"\nCausaste {dano} de dano!")
        else:
            print("\n❌ Sem mana!")
            continue
    elif opcao == "2":
        if mana_mago >= 10:
            hp_mago = mecanicas_avancado.usar_pocao(hp_mago, hp_max)
            mana_mago -= 10
            print(f"\n🧪 Curado! Vida atual: {hp_mago} HP.")
        else:
            print("\n❌ Sem mana!")
            continue
    elif opcao == "3":
        print("Fugiste!")
        break

    # Turno do Inimigo
    if hp_monstro > 0:
        sleep(0.8)
        dano_m = mecanicas_avancado.calcular_dano(randint(8, 15), 3)
        hp_mago -= dano_m
        print(f"👹 O Monstro causou {dano_m} de dano.")

# --- Lógica Pós-Combate (Avançado) ---
if hp_monstro <= 0:
    print("\n🏆 DERROTASTE O MONSTRO!")
    # SUBIDA DE NÍVEL
    nivel += 1
    hp_max = 70
    hp_mago = hp_max
    mana_mago = 50
    print(f"✨ LEVEL UP! Agora és Nível {nivel}!")
    print(f"❤️ Nova Vida Máxima: {hp_max}")
    print("✨ Mana totalmente restaurada!")
elif hp_mago <= 0:
    print("\n💀 Foste derrotado...")