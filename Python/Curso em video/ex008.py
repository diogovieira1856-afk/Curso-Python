n=float(input('Digite um valor: '))
print('A medida de {} m corresponde a'.format(n))
print('{}km \n{}hm \n{}dam \n{}dm \n{}cm \n{}mm'.format( (n/1000),(n/100),(n/10),int(n*10),int(n*100),int(n*1000)))
