import subprocess
import os

restaurantes = [{'nome': 'Restaurante A', 'categoria': 'Italiano', 'ativo': False},
               {'nome': 'Restaurante B', 'categoria': 'Mexicana', 'ativo': False}]

def exibir_nome_do_programa():
      print("""
            ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
            ─██████████████─██████████████─██████████████───██████████████─████████████████──────██████████████─████████──████████─██████████████─████████████████───██████████████─██████████████─██████████████─
            ─██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██───██░░░░░░░░░░██─██░░░░░░░░░░░░██──────██░░░░░░░░░░██─██░░░░██──██░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░░░██───██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
            ─██░░██████████─██░░██████░░██─██░░██████░░██───██░░██████░░██─██░░████████░░██──────██░░██████████─████░░██──██░░████─██░░██████░░██─██░░████████░░██───██░░██████████─██░░██████████─██░░██████████─
            ─██░░██─────────██░░██──██░░██─██░░██──██░░██───██░░██──██░░██─██░░██────██░░██──────██░░██───────────██░░░░██░░░░██───██░░██──██░░██─██░░██────██░░██───██░░██─────────██░░██─────────██░░██─────────
            ─██░░██████████─██░░██████░░██─██░░██████░░████─██░░██──██░░██─██░░████████░░██──────██░░██████████───████░░░░░░████───██░░██████░░██─██░░████████░░██───██░░██████████─██░░██████████─██░░██████████─
            ─██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░░░██─██░░██──██░░██─██░░░░░░░░░░░░██──────██░░░░░░░░░░██─────██░░░░░░██─────██░░░░░░░░░░██─██░░░░░░░░░░░░██───██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
            ─██████████░░██─██░░██████░░██─██░░████████░░██─██░░██──██░░██─██░░██████░░████──────██░░██████████───████░░░░░░████───██░░██████████─██░░██████░░████───██░░██████████─██████████░░██─██████████░░██─
            ─────────██░░██─██░░██──██░░██─██░░██────██░░██─██░░██──██░░██─██░░██──██░░██────────██░░██───────────██░░░░██░░░░██───██░░██─────────██░░██──██░░██─────██░░██─────────────────██░░██─────────██░░██─
            ─██████████░░██─██░░██──██░░██─██░░████████░░██─██░░██████░░██─██░░██──██░░██████────██░░██████████─████░░██──██░░████─██░░██─────────██░░██──██░░██████─██░░██████████─██████████░░██─██████████░░██─
            ─██░░░░░░░░░░██─██░░██──██░░██─██░░░░░░░░░░░░██─██░░░░░░░░░░██─██░░██──██░░░░░░██────██░░░░░░░░░░██─██░░░░██──██░░░░██─██░░██─────────██░░██──██░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─██░░░░░░░░░░██─
            ─██████████████─██████──██████─████████████████─██████████████─██████──██████████────██████████████─████████──████████─██████─────────██████──██████████─██████████████─██████████████─██████████████─
            ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────\n
      """)


def exibir_menu():
      print('Bem-vindo ao Sabor Express!')
      print('1. Cadastrar Restaurante'
            '\n2. Listar Restaurantes'
            '\n3. Alterar estado do Restaurante'
            '\n4. Sair')

def finalizar_app():
      exibir_subtitulo('Saindo do Sabor Express. Até logo!')

def voltar_ao_menu():
      input('\nPressione Enter para continuar...')
      main()

def opcao_invalida():
      print('Opção inválida. Por favor, escolha uma opção válida.\n')
      voltar_ao_menu()
      
def exibir_subtitulo(subtitulo):
      os.system('cls')
      linha = '*' * (len(subtitulo) + 8)
      print(linha)
      print(f'--- {subtitulo} ---\n')
      print(linha)

def cadastrar_restaurante(): ## Permitir ao usuário cadastrar um restaurante, solicitando o nome e a categoria do restaurante, e armazenar essas informações em uma lista ou dicionário.
      exibir_subtitulo('Cadastro de Restaurante')
      nome_restaurante = input('Digite o nome do restaurante: ')
      if nome_restaurante != "":
            categoria = input(f'Digite a categoria do restaurante {nome_restaurante}: ')
            print(f'Restaurante "{nome_restaurante}" cadastrado com sucesso!')
            dados_do_restaurante = {'nome': nome_restaurante, 'categoria': categoria, 'ativo': False}
            restaurantes.append(dados_do_restaurante)
      else:
            print('Opção inválida. Por favor, cadastre um nome válido.\n')
            voltar_ao_menu()
      voltar_ao_menu()

def listar_restaurantes(): ## Listar os restaurantes cadastrados, mostrando o nome, categoria e status (ativado/desativado)
      exibir_subtitulo('Lista de Restaurantes Cadastrados')
      print(f"{'Nome do restaurante'} | {'Categoria'} | {'Status'}")
      if restaurantes:
            for restaurante in restaurantes:
                 print(f'- {restaurante["nome"]} ({restaurante["categoria"]}) - {"Ativado" if restaurante["ativo"] else "Desativado"}')

      else:
            print('Nenhum restaurante cadastrado.')
      voltar_ao_menu()

def alterar_status_restaurante(): ## Permitir ao usuário ativar ou desativar um restaurante, alterando seu status de ativo para inativo ou vice-versa.
      exibir_subtitulo('Ativar Restaurante')
      if restaurantes:
            for restaurante in restaurantes:
                 print(f'- {restaurante["nome"]} ({restaurante["categoria"]}) - {"Ativado" if restaurante["ativo"] else "Desativado"}')
                 
      nome_restaurante = input('\nDigite o nome do restaurante que deseja ativar: ')
      for restaurante in restaurantes:
            if restaurante['nome'].lower() == nome_restaurante.lower():
                  restaurante['ativo'] = not restaurante['ativo']
                  print(f'Restaurante "{restaurante["nome"]}" { "ativado" if restaurante["ativo"] else "desativado" } com sucesso!')
                  break
      else:
            print(f'Restaurante "{nome_restaurante}" não encontrado.')
      voltar_ao_menu()


def escolher_opção(): ## Permitir ao usuário escolher uma opção do menu e executar a ação correspondente, como cadastrar um restaurante, listar os restaurantes ou alterar o status de um restaurante.
      try:
            opcao_escolhida = int(input('Escolha uma opção: '))
            print(f'Opção escolhida: {opcao_escolhida}')

      
            if opcao_escolhida == 1:
                  print('Cadastrar Restaurante')
                  cadastrar_restaurante()

            elif opcao_escolhida == 2:
                  print('Listar Restaurantes')
                  listar_restaurantes()

            elif opcao_escolhida == 3:
                  alterar_status_restaurante()

            elif opcao_escolhida == 4:
                  finalizar_app()
            
      except:
            opcao_invalida()
            

def main():
      os.system('cls')
      exibir_nome_do_programa()
      exibir_menu()
      escolher_opção()

if __name__ == '__main__':
      main()