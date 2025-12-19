"""Crie um programa em Python que desenhe uma pirâmide no ecrã utilizando o carácter barra ("/"). O programa deve permitir que o utilizador escolha o tamanho da estrutura. O funcionamento deve ser o seguinte:

Solicitar ao utilizador um número inteiro "n", que representa a altura da pirâmide (número de linhas).

Para cada linha, o programa deve calcular e imprimir o número correto de espaços em branco antes das barras, para que a pirâmide fique perfeitamente alinhada ao centro.

Em cada linha "i", o programa deve imprimir "i" barras, separadas por um espaço entre elas.

Resposta Esperada (Exemplo com n = 3):

Digite a altura da pirâmide: 3
   /  (3 espaços)
  / / ( 2 espaços)
 / / / (1 espaços)
"""


















from time import sleep

# 1. Solicita a altura ao utilizador
n = int(input("Qual a altura da pirâmide? "))

print("\nA construir a pirâmide...\n")

# 2. Ciclo para percorrer cada nível da pirâmide
for i in range(1, n + 1):
    # 3. Calcula e cria os espaços iniciais para alinhar ao centro
    # Na linha 1 de uma pirâmide de 3, precisamos de 2 espaços
    espacos = " " * (n - i)
    
    # 4. Cria a string com as barras separadas por um espaço
    # Na linha 1 teremos "/ ", na linha 2 teremos "/ / ", etc.
    barras = "/ " * i
    
    # 5. Imprime a combinação de espaços e barras
    print(espacos + barras)
    sleep(1)