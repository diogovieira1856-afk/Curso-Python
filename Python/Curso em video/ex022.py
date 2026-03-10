# Crie um programa que leia o nome completo de uma pessoa e mostre:

nome=str(input('Digite o nome completo: ').strip())
#nome = 'Ricardo Vieira Alves'
print('Analisando .....')
print('O nome com todas as letras maiúsculas:{}'.format(nome.upper()))
print('O nome com todas minúsculas: {}'.format(nome.lower()))
print('Quantas letras ao todo (Sem considerar espaços):{}'.format(len(nome)-nome.count(' ')))
print('Quantas letras tem o primeiro nome:{}'.format(nome.find(' ')))