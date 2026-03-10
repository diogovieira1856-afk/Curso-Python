a=float(input('Altura da parede: '))
l=float(input('Largura da parede: '))
print('Sua parede tem a dimensão de {}x{} e sua área é de {:.1f}m²'.format(l,a,(l*a)))
print('Para pintar essa parede, você precisará de {:.1f}L de tinta.'.format(((l*a)/2)))

