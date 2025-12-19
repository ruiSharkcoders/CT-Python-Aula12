"""Enunciado: Implemente uma contagem decrescente básica para um lançamento espacial. O programa deve:

Solicitar o tempo de espera ao utilizador.

Exibir cada segundo da contagem no ecrã com uma pausa real de 1 segundo entre eles.

Ao chegar ao fim, exibir a mensagem "Lançar ...".

Resposta Esperada (Exemplo com 3 segundos): Qual o tempo de lançamento? 3 O foguete será lançado em 3 2 1 Lançar ..."""





sleep(1)




import time








from time import sleep
contador=int(input("Qual o tempo de lançamento? "))
print("O foguete será lançado em")
while (contador>0):
    print(contador)
    contador-=1
    sleep(1)
print("Lançar ...")