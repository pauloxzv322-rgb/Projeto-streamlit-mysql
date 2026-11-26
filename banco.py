import mysql.connector
import pandas as pandas

# Construir a conexao com o serviodor MYSQL
def conectar():
    conexao = mysql.connector.connect(
        host= "localhost", # onde esta o MYSQL
        user = "app_hotfrut", # o user do app
        password= "App@Horti2026",
        database = "hortfrut" #o banco que vamos usar
    )
    return conexao

def cadastrar(nome, categoria, preco):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO produto (nome, categoria, preco) VALUES (%s, %s, %s)",
            (nome, categoria, preco)
        )
        conexao.commit()
    finally:
        if "cursor" in locals():
            cursor.close()
        if "conexao" in locals():
            conexao.close()

