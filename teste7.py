def alugue_carros(dias,carro):
    carros = {
        "gol": 75,
        "palio": 90,
        "corsa": 100,
        "jetta": 150,
    }
    if carro in carros:
        return carros[carro] * dias
    else:
        return 0
carro = input("digite o modelo do carro:").lower()
dias = int(input("digite a quantidade de dias:"))
valor = alugue_carros(dias,carro)
if valor >0:
    print(f"o valor do aluguel do {carro} por {dias} dias é de R${valor:.2f}")
else:
    print("modelo do carro nao encontrado")

    
