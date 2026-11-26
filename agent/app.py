import sqlite3
import hashlib

def fazer_login(usuario, senha):
    # 1. Estabelece a conexão com o arquivo do banco de dados SQLite
    conexao = sqlite3.connect('banco_de_dados.db')
    
    # 2. Cria o objeto cursor, necessário para executar comandos SQL no banco
    cursor = conexao.cursor()
    
    # 3. Converte a senha fornecida em bytes (.encode()) e gera o hash SHA-256 (.hexdigest())
    # Isso garante que faremos a comparação usando hashes, sem expor a senha pura
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    
    # 4. Define a consulta SQL estruturada
    # O uso de "?" (Prepared Statements) impede ataques de SQL Injection
    query = "SELECT * FROM usuarios WHERE username = ? AND password_hash = ?"
    
    # 5. Executa a consulta passando as variáveis de forma segura para substituir as "?"
    cursor.execute(query, (usuario, senha_hash))
    
    # 6. Busca a primeira linha correspondente ao resultado da busca no banco de dados
    resultado = cursor.fetchone()
    
    # 7. Fecha a conexão com o banco de dados para liberar recursos do sistema
    conexao.close()
    
    # 8. Retorna uma mensagem de sucesso se encontrou o usuário, ou nega se estiver incorreto
    return "Acesso Permitido!" if resultado else "Acesso Negado."
