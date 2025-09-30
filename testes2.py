# while
# Enquanto for verdadeiro !!!!

'''
numeroSecreto = 8
palpite = int(input('escolha um número: '))

while palpite != numeroSecreto:
    print('hahahah errou !!!!')
    palpite = int(input('escolha outro número: '))

print('\nUfa.... até que enfim... ')

'''

# Jogo dê um ponto para cada número par digitado
# um ponto negativo para cada número ímpar
print('''

      Jogo de Número Par .....

      Digite vários números o mais rápido que você puder !!!!

      Cada número par, você ganha um ponto CERTO
      Cada número ímpar, você ganha um ponto ERRADO

      Para encerrar a partida, digite 0.
                                        
                            &gt;&gt;&gt;&gt;&gt;&gt;&gt;_____________________\`-._
                            &gt;&gt;&gt;&gt;&gt;&gt;&gt;                     /.-'

''')


# Placar
certo = 0
errado = 0

palpite = int(input('Digite um número par: '))

while True:
    if palpite == 0:
        print('\njogo encerrado')
        break
    elif palpite % 2 == 0:
        print('Certo Número PAR !')
        #certo = certo + 1
        certo += 1
        palpite = int(input('Digite outro número par: '))
    elif palpite % 2 == 1:
        print('ERROU, meu digite um número PAR...')
        print('Aff... ganhou um ponto negativo')
        errado += 1 
        palpite = int(input('Digite outro número par: '))


total = certo + errado
conta = certo / total
print('\n\nResultado do Jogo:')
print(f'Total de Palpites: {total}')
print(f'         Acertos: {certo}')
print(f'         Erros: {errado}')

print(f'\nPorcentagem de acertos: {conta:.2%}\n')


    
