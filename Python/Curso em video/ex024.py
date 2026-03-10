nome=str(input('Digite o nome da sua cidade:')).strip()
#nome= 'Santo Andre'.strip()
#print('Essa cidade começa com Santo:','SANTO' in nome.upper()[0:(nome.find(' '))])
print(nome[:5].upper() =='SANTO')