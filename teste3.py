altura= float(input("Digite a altura da parede em metros:"))

largura = float(input("digite a largura da parede em metros:"))

area = altura * largura 

tinta = area / 2

print(f'A area de sua parede e de {area} metros quadrados')
print(f'para pintar a parede voce precisara de {tinta} litros de tinta')

produto = float(input("digite o valor do produto:"))
desconto = produto * 0.15
preco_final = produto - desconto
print(f'o valor do produto com desconto de 15% e de R${preco_final:.2f}')

salario = float(input('digite o valor do salario do funcionario:'))
aumento =  salario * 0.15
salario_final = salario + aumento
print(f"o salario final do funcionario com aumento de 15% e de R${salario_final:.2f}")