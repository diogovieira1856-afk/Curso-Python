from math import hypot
#import math
cop=float(input('Comprimento do cateto oposto: '))
cad=float(input('Comprimento do cateto adjacente: '))
#hi = math.sqrt(math.pow(cop,2)+ math.pow(cad,2))
hi= hypot(cop,cad)
input('O valor da Hipotenusa: {:.2f}'.format(hi))
