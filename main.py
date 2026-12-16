import sqlite3


conexao = sqlite3.connect("meu_banco.db") #Conectando com o banco de dados (ou criando um novo)
cursor = conexao.cursor() #Criando curso

#Escrevendo um comando SQL para criar uma tabela 
comando_sql = """  
CREATE TABLE IF NOT EXISTS USUARIOS (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL

) 
"""
#executando comando SQL
cursor.execute(comando_sql)

#salvando Alterações no banco de dados
conexao.commit()

#fechando conexao com banco de dados
conexao.close()

print("Banco de dados criado com sucesso!")