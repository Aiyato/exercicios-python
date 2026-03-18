import json
# 
def cadastro_cliente(nome, idade, email): #função para cadastrar cliente
    cliente = {
        "nome": nome,
        "idade": idade,
        "email": email
    }
    try:#tenta abrir o arquivo clientes.json para ler os clientes cadastrados
        with open("clientes.json", "r") as file:#tenta abrir o arquivo clientes.json para ler os clientes cadastrados
            clientes = json.load(file)#tenta abrir o arquivo clientes.json para ler os clientes cadastrados, se o arquivo não existir ele será criado
    except FileNotFoundError:#se o arquivo clientes.json não existir, a lista de clientes será inicializada como vazia
        clientes = []#se o arquivo clientes.json não existir, a lista de clientes será inicializada como vazia
    clientes.append(cliente)#adiciona o cliente cadastrado na lista de clientes
    with open("clientes.json", "w") as file:#abre o arquivo clientes.json para escrever os clientes cadastrados, se o arquivo não existir ele será criado
        json.dump(clientes, file, indent=4) #escreve a lista de clientes no arquivo clientes.json, se o arquivo não existir ele será criado
