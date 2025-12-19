
def calcular_dano(ataque, defesa):
    """Calcula o dano final garantindo que o mínimo é 1."""
    resultado = ataque - defesa
    return resultado if resultado > 0 else 1

def usar_pocao(vida_atual):
    """Cura o jogador sem ultrapassar o limite de 50 HP."""
    nova_vida = vida_atual + 15
    return min(nova_vida, 50)

def menu_combate():
    """Exibe a interface de opções."""
    print("\n" + "="*20)
    print("  ESCOLHA A SUA AÇÃO")
    print("="*20)
    print("1. Ataque Mágico (5 Mana)")
    print("2. Beber Poção (10 Mana)")
    print("3. Fugir da Batalha")
    print("-" * 20)