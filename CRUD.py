#neste codigo tentarei fazer um crud em py(create, read, update, delete)

import mysql.connector
import pandas as pd
import warnings
import time
import os


warnings.filterwarnings('ignore', 'pandas only supports SQLAlchemy.*')

conexao =  mysql.connector.connect(
    host= '"SEU_LOCALHOST_AQUI"',
    user= '"SEU_USER_AQUI"',
    password='"SUA_SENHA_AQUI"',
    database= '"SUA_DB_AQUI"',
)

cursor =  conexao.cursor()

def mostrar_tabela_vendas(cursor):
    comando=f'SELECT * FROM vendas'
    cursor.execute(comando)
    dbview= cursor.fetchall()
    return dbview

def mostrar_em_dataframe(conexao_bd):
    comando=f'SELECT * FROM vendas' 
    df = pd.read_sql(comando, conexao_bd)

    return df

def limpar_tela():
    if os.name == 'nt':
        os.system('cls'
                )
    else:
        os.system('clear')


while True:
    print()
    print("gostaria de fazer oque no seu crud:")
    print()
    print("(1) inserir dados do produto na tabela")
    print("(2) ver a tabela")
    print("(3) alterar dados da tabela")
    print("(4) deletar dados da tabela")
    print("(5) parar o programa")

    selecao = input('digite a opcao escolhida: ')

    if selecao == '1':
        limpar_tela()
        print("---inserindo dados---")
        nome_produto=input('insira o nome do produto: ')
        valor=input("insira o valor do produto: ")
        comando=f'INSERT INTO vendas(nome_produto, valor) VALUES ("{nome_produto}", {valor})'
        cursor.execute(comando)
        conexao.commit()#commit sempre que fazer alteracao no banco
        limpar_tela()
        print(f"produto {nome_produto}, foi adicionado ao seu banco de dados! com o valor de {valor} ")

    elif selecao == "2":
        limpar_tela()
        print("---mostrando tabela abaixo---")#select/read ver o banco de dados
        print()
        vertabela=mostrar_tabela_vendas(cursor)
        print()
        print()
        verdf = mostrar_em_dataframe(conexao)
        print(vertabela)
        print(verdf)

    elif selecao == "3":
        limpar_tela()
        print('---alterando dado---')
        verdf = mostrar_em_dataframe(conexao)
        print(verdf)
        id_alteracao = input("insira o id do dado que voce deseja alterar: ")
        columns_alteracao = input("qual coluna deseja alterar(nao podemos mexer na coluna de id): ")
        alteracao = input("qual alteracao deseja fazer? respeitando o banco de dados! ")

        comando=f'UPDATE vendas SET {columns_alteracao} = "{alteracao}" WHERE idvendas = {id_alteracao}'
        cursor.execute(comando)
        conexao.commit()#commit sempre que fazer alteracao no banco
        print("alterando dados...")
        verdf = mostrar_em_dataframe(conexao)
        print(verdf)

    elif selecao == "4":
        limpar_tela()
        print("---deletando dados---")
        verdf =  mostrar_em_dataframe(conexao)
        print(verdf)
        dado_delete = input("qual produto voce gostaria deletar(digite o id): ")
        comando=f'DELETE FROM VENDAS WHERE idvendas = {dado_delete}'
        cursor.execute(comando)
        conexao.commit()#commit sempre que fazer alteracao no banco
        verdf = mostrar_em_dataframe(conexao)
        print(verdf)

    elif selecao == "5":
        limpar_tela()
        print("desligando o crud")
        time.sleep(0.5)
        print("1")
        time.sleep(1)
        print("2")
        time.sleep(1)
        print("3")
        time.sleep(1)
        print("4")
        time.sleep(1)
        print("5")
        time.sleep(1)
        limpar_tela()
        print("programa desligado com sucesso!")
        break


    else:
        print('selecione uma opco valida!')
        

#essa parte sempre vai ficar no final por questao de logica, fechamento da conexao do banco de dados!
cursor.close()
conexao.close()
