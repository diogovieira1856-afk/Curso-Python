n=str(input('Digite o nome completo:')).strip()
#nome='Ana Maria de Souza'
#nome='João da Silva Matos Alves de Souza Araujo'.strip()
nome= n.split()
print('Muito prazer em te conhecer!')
#print('Primeiro nome:',nome[0:nome.find(' ')])
#print('Ultimo nome:',nome[nome.rfind(' '):])
print('Seu primeiro nome é {}'.format(nome[0]))
print('Seu último nome é {}'.format(nome[len(nome)-1]))