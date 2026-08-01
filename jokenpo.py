from random import randint
from time import sleep

itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0,2) 
print('suas opcoes sao:\n [0] Pedra \n [1] Papel \n [2]  Tesoura')
jogador = int(input('qual sua jogada?'))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!!')
print ( '#' * 25)
print('Computador Jogou {}'.format(itens[computador]))
print('Jogador Jogou {}'.format(itens[jogador]))
print ( '#' * 25)
if computador == 0:
    if jogador == 0:
        print('EMPATE')
    elif jogador ==1:
        print( 'JOGADOR VENCEU')
    elif jogador == 2:
        print('COMPUTADOR VENCEU')
    else:
        print('JOGADA INVALIDA')
    
elif computador == 1:
    if jogador == 0:
        print('COMPUTADOR VENCEU')
    elif jogador ==1:
        print( 'EMPATE')
    elif jogador == 2:
        print('JOGADOR VENCEU')
    else:
        print('JOGADA INVALIDA')

elif computador == 2:
    if jogador == 0:
        print ('JOGADOR VENDCEU')

    elif jogador == 1 :
        print('COMPUTADOR VENCEU')
    
    elif jogador == 2:
        print('EMPATE')
    