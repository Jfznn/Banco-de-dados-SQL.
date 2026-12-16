import sqlite3

conexao = sqlite3.connect("meu_banco.db")
cursor = conexao.cursor()

nome = input("Digite o nome: ")
email = input("Digite o email: ")

comando_sql = f"INSERT INTO usuarios (nome, email) VALUES (?, ?)"

try:
    cursor.execute(comando_sql,(nome , email))
    conexao.commit()

    print(f"Usuaro: {nome} inserido com sucesso!")
except sqlite3.IntegrityError:
    print("Erro: Email ja cadastrado!")
except Exception as e:
    print(f"Ocoreu um erro: {e}")
    
conexao.close()    
    
