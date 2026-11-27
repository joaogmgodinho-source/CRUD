import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",           # Endereço do servidor MySQL
        user="root",                # Usúario do banco de dados
        password="root@root",       # Senha do MySQL (altere se houver)
        database="achodos_perdidos" # Nome do banco criado no Módulo 2
    )













