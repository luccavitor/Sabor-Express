# biblioteca usada para limpar o terminal
import os

def exibir_nome_do_programa():
    print("""

      
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░

""")

def exibir_menu():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    # chamando a função para limpar o terminal
    os.system('cls')
    print('Encerrando o programa...\n')

def exibir_opcao():
    ## Coloquei o input dentro de uma variável para armazenar a opção escolhida pelo usuário
    opcao_escolhida = int(input('Escolha uma opção:   '))

    if opcao_escolhida == 1:
        print('Você escolheu a opção 1: Cadastrar restaurante')
    elif opcao_escolhida == 2:
        print('Você escolheu a opção 2: Listar restaurante')
    elif opcao_escolhida == 3:
        print('Você escolheu a opção 3: Ativar restaurante')
    else:
        finalizar_app()


#Função main
def main():
    exibir_nome_do_programa()
    exibir_menu()
    exibir_opcao()

# Comando para executar o código apenas quando o arquivo
# for executado diretamente
if __name__ == '__main__':
   main()