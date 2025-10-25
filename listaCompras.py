import os

def limparConsole():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibirMenu():
	print("LISTA DE COMPRAS")
	print("Escolha a operação desejada:")
	print("1 - Adicionar produto\n2 - Remover produto\n3 - Pesquisar produtos\n4 - Sair do programa")
	option = int(input())
	return option

def addProduto(index):
	produto = {"nome" : "", "id" : "", "unidadeMed" : "", "quantidade": "", "descricao": ""}

	produto['nome'] = str(input("Defina o nome do produto: "))
	qtd = float(input('Qual a quantidade: '))
	resp = 0
	while resp != 1 and resp != 2 and resp != 3 and resp != 4 and resp != 5 and resp != 6 and resp != 4 :
		print('')
		resp = int(input("Qual a unidade de medida?\n1 - Quilograma\n2 - Grama\n3 - Litro\n4 - Mililitro\n5 - Unidade\n6 - Metro\n7 - Centímetro\n"))	

		if resp == 1:
			uni = 'kg'
		elif resp == 2:
			uni = 'g'
		elif resp == 3:
			uni = 'L'
		elif resp == 4:
			uni = 'ml'
		elif resp == 5:
			uni = 'uni'
		elif resp == 6:
			uni = 'm'
		elif resp == 7:
			uni = 'cm'

	produto['quantidade'] = qtd
	produto['unidadeMed'] = uni
	produto['descricao'] = str(input('Qual a descrição do produto: '))
	produto["id"] = index

	return produto

def listarProdutos(produtos):
    if len(produtos) == 0:
        print("\nNenhum produto na lista ainda.\n")
    else:
        print("\n~~~~~~Produtos na lista de compras:~~~~~~~\n")
        for p in produtos:
            print(f"ID: {p['id']} | Nome: {p['nome']} | Quantidade: {p['quantidade']} {p['unidadeMed']} | Descrição: {p['descricao']}")
        print()

def excluirProduto(produtos):
	idProd = int(input('Digite o ID do produto que deseja remover: '))
	newArray = []

	encontrado = False
	for item in produtos:
			if item["id"] != idProd:
						newArray.append(item)
			else:
					encontrado = True

	produtos = newArray

	if encontrado:
			print("\n Produto removido com sucesso!")
	else:
			print("\nNenhum produto encontrado com esse ID.")
	input("pressione qualquer tecla para fechar")

def ProcurarProduto(produtos):
	nome = input('Digite o nome do produto: ')
	data = []

	for item in produtos:
		if nome in item['nome']:
			data.append(item)

	print("Econtrados: ", len(data))
	listarProdutos(data)

	input("pressione qualquer tecla para fechar")

produtos = []
index = 0
resp = 0

while resp != 4:
	limparConsole()
	listarProdutos(produtos)
	resp = exibirMenu()

	limparConsole()
	if resp == 1:
		index = index + 1
		produtos.append(addProduto(index))
	elif resp == 2:
		excluirProduto(produtos)
	elif resp == 3:
		ProcurarProduto(produtos)
	elif resp == 4:
		print("Obrigado por usar nosso software")