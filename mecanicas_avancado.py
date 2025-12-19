import random

def calcular_dano(ataque, defesa):
    """Calcula o dano com 15% de hipótese de ser crítico (dobro)."""
    sorteio = random.randint(1, 100)
    dano_base = ataque - defesa
    if dano_base <= 0:
        dano_base = 1
        
    if sorteio <= 15: # 15% de probabilidade
        print("💥 GOLPE CRÍTICO!")
        return dano_base * 2
    
    return dano_base

def usar_pocao(vida_atual, limite_max):
    """Cura o jogador respeitando o limite do nível atual."""
    nova_vida = vida_atual + 15
    if nova_vida > limite_max:
        return limite_max
    return nova_vida

def menu_combate():
    print("\n" + "="*20)
    print("  ESCOLHA A SUA AÇÃO")
    print("="*20)
    print("1. Ataque Mágico (5 Mana)")
    print("2. Beber Poção (10 Mana)")
    print("3. Fugir")