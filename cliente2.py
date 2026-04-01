import requests

API_URL = 'http://127.0.0.1:8000'

def tratar_resposta(resp: requests.Response)
    '''Imprimir de forma amigável a resposta da API, tratando erros'''
    try:
        data = resp.json()

def listar_livros():
    resp = requests.get(f'{API_URL}/etfs')
    print('\n Listar livros')
    tratar_resposta(resp)


def menu():
    while True:
        print('\n=== CLIENTE API DE ETFs ===')
        print('1. Listar ETFs')
        print('0. Sair')

        opcao = input('Escolha a opção: ').strip()

        if opcao == 1:
            listar_livros()
        elif opcao == 0:
            print('Encerrando cliente')
            break

if __name__=='__main__':
    menu()