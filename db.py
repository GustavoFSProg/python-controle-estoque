import sqlite3

DATABASE="estoque.db"
LIMIAR_ESTOQUE_BAIXO=10

def get_db_connection():

    conn = sqlite3.connect(DATABASE) 
    conn.row_factory = sqlite3.Row
    
    return conn

def init_db():
    conn = get_db_connection()
    with open('schema.sql', 'r', encoding='utf-8') as f:
        conn.executescript(f.read())
        conn.commit()
        conn.close()
        print("Banco de dados Criado!")
        
        return conn
        

def criar_produto(nome, sku, descricao, preco, quantidade, localizacao):
    conn = get_db_connection()
    conn.execute(
        '''INSERT INTO produtos (nome, sku, descricao, preco, quantidade, localizacao)
           VALUES (?, ?, ?, ?, ?, ?)''',
        (nome, sku, descricao, preco, quantidade, localizacao)
    )
    conn.commit()
    conn.close()
    print("Produto Criado!")
    
    
criar_produto("Monitor", "05", "Genius",889, 12, "estoque-1")