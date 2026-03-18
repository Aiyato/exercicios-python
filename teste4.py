dias = int(input('quantos dias voce passara com o carro alugado?'))
celta = 90
gol = 120
jetta = 150
passati = 200
carro = input("qual carro voce deseja alugar? (celta,gol,jetta ou passati)")
if carro == 'celta':
    valor = dias * celta
elif carro == 'gol':
    valor = dias * gol
elif carro == 'jetta':
    valor = dias * jetta 
elif carro == 'passati':    valor = dias * passati
else:    valor = 0
if valor > 0:    print(f'o valor total do aluguel do {carro} por {dias} dias e de R${valor:.2f}')
else:    print('carro invalido, por favor escolha entre celta, gol, jetta ou passati') 