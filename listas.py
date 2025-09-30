# Tuplas
# São listas "IMUTÁVEIS" (não pode ser alterada)
# (  )

diasSemana = ('segunda','terça','quarta','quinta','sexta')
'''
print(diasSemana)

#imprimir uma posição, lembre-se matriz começa com 0
print(diasSemana[5])
'''
##############################################################

# Lista, é um tipo de lista que pode ser manipulada
# [ ]
motos = ['Srad 750','Hunter 350','Twister 250','Lander 250']
print(motos)
print(motos[2])

# adicionar um item na lista
motos.append('Harley Davidson Iron 883')
print(motos)

# remover um item da lista
#motos.remove('Srad 750')
#print(motos)
#motos.pop(3)
#print(motos)


#motos.sort() #ordena em ordem alfabética
print(motos)

####################################################################################

# Introdução - Laços de Repetição

# For
print()

for dias in diasSemana:
    print(f' {dias}-feira')

print()

print()

for i in motos:
    print(i)

print()
print()
############################################################

# Dicionário
# Dicionários são um tipo de lista no formato  "CHAVE" : "VALOR"
# Muito importante para quem trabalha com dados e API
# { }

agendaTelefone = {
    'Thiago' : '(11) 9 7281-1432',
    'Fabio' : '(11) 9 9999-8888',
    'Patricia' : '(11) 9 7777-6666'
}

print(agendaTelefone['Patricia'])

print()

print('Agenda de Contatos')
for i in agendaTelefone:
    print(f' Contato:{i}, Telefone:{agendaTelefone[i]}')

