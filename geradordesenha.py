import random

tamanho = int(input('Qual o tamanho da sua senha?: '))

minuscula = 'abcdefghijklmnopqrstuvwxyz'
maiuscula = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
numero = '0123456789'
simbolo = '!@#$%¨&*'

resposta0 = input('Incluir maiuscula? [S/N]').upper()
resposta1 = input('Incluir numero? [S/N]').upper()
resposta2 = input('Incluir simbolo? [S/N]').upper()

caracter = minuscula

if resposta0 == 'S':
    caracter += maiuscula

if resposta1 == 'S':
    caracter += numero

if resposta2 == 'S':
    caracter += simbolo

senha = ''

for i in range(tamanho):
    caracter_aleatorio = random.choice(caracter)
    senha += caracter_aleatorio

print(f'Sua senha é: {senha}')