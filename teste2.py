

n_2 = 9
print(f"O dobro de {n_2} é {n_2 * 2}, o triplo é {n_2 * 3} e a raiz quadrada é {n_2 ** (1/2)}")

media_1 = float(input('Digite a primeira nota:'))
media_2 = float(input('Digite a segunda nota:'))
media_final = (media_1 + media_2) / 2
print(f'A média entre {media_1} e {media_2} é igual a {media_final}')

metros= float(input('digite um valor em metros: '))
centimetros = metros *100
milimetros = metros * 1000
print(f'o valor de {metros} metros corresponde a {centimetros} centimetros e {milimetros} milimetros')

taboada = int(input('digite um numero para ver a sua taboada:'))
print(f'{taboada} x 1 = {taboada * 1}')
print(f'{taboada} x 2 = {taboada * 2}') 
print(f'{taboada} x 3 = {taboada * 3}')
print(f'{taboada} x 4 = {taboada * 4}')
print(f'{taboada} x 5 = {taboada * 5}')
print(f'{taboada} x 6 = {taboada * 6}')
print(f'{taboada} x 7 = {taboada * 7}')
print(f'{taboada} x 8 = {taboada * 8}')
print(f'{taboada} x 9 = {taboada * 9}')
print(f'{taboada} x 10 = {taboada * 10}')

real = float(input('quantos reais voce tem na carteira?'))
dolar = 5.33
conversao = real / dolar
print(f'com R${real} voce pode comprar US${conversao:.2f}')