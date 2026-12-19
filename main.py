import os

pecas = [
    {"codigo": 'P001', "descricao": "Parafuso M8", "quantidade": 150},
    {"codigo": 'P002', "descricao": "Arruela lisa 8mm", "quantidade": 300},
    {"codigo": 'P003', "descricao": "Porca sextavada M8", "quantidade": 0},

]


def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu principal: ')
    os.system('cls')
    main()


def listar_pecas():
    os.system('cls')
    print('''\n===== Listando as Peças ===== \n''')
    if len(pecas) == 0:
        print("Nenhuma peça encontrada")
        voltar_ao_menu_principal()
        return
    else:
        for peca in pecas:
            codigo_peca = peca["codigo"]
            descricao_peca = peca["descricao"]
            quantidade_peca = peca["quantidade"]
            print(f'[{codigo_peca}] {descricao_peca} - {quantidade_peca} un')

    voltar_ao_menu_principal()


def cadastrar_nova_peca():
    while True:
        codigo_nova_peca = input('Codigo da peça: ').strip().upper()
        if codigo_existe(codigo_nova_peca):
            print(f'Já existe uma peça com o codigo {codigo_nova_peca}')
        else:
            break

    descricao_nova_peca = input('Descrição da peça: ')
    quantidade_nova_peca = int(input('Quantidade de peça: '))

    nova_peca = {
        "descricao": descricao_nova_peca,
        "quantidade": quantidade_nova_peca,
        "codigo": codigo_nova_peca
    }

    pecas.append(nova_peca)

    print(f'Peça {codigo_nova_peca} cadastrada com sucesso!')
    voltar_ao_menu_principal()


def consultar_peca():
    if len(pecas) == 0:
        print("Nenhuma peça cadastrada")
        voltar_ao_menu_principal()
        return
    else:
        peca_consultado = input("Codigo da peça que deseja consultar: ").strip().upper()

        for peca in pecas:
            codigo_peca = peca["codigo"]
            descricao_peca = peca["descricao"]
            quantidade_peca = peca["quantidade"]

            if peca_consultado == peca["codigo"]:
                print(f'[{codigo_peca}] {descricao_peca} - {quantidade_peca} un')
                break
        else:
            print("Peça não encontrada")

    voltar_ao_menu_principal()


def menu_principal():
    print('''
1 - Listar peças
2 - Cadastrar peça
3 - Consultar peça
4 - Sair
''')


def escolher_opcao():
    try:
        opcao = int(input('''Digite a opção: '''))
    except ValueError:
        print("Opção inválida")
        voltar_ao_menu_principal()
        return

    if opcao == 1:
        listar_pecas()
    elif opcao == 2:
        cadastrar_nova_peca()
    elif opcao == 3:
        consultar_peca()
    elif opcao == 4:
        print("Encerrando...")
    else:
        print("Opção inválida")
        voltar_ao_menu_principal()


def codigo_existe(codigo):
    for peca in pecas:
        if peca["codigo"] == codigo:
            return True
    return False


def main():
    menu_principal()
    escolher_opcao()


if __name__ == '__main__':
    main()
