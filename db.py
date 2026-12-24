import sqlite3

DATABASE="estoque.db"
LIMIAR_ESTOQUE_BAIXO=10

def get_db_connction():

    conn = sqlite3.connect(DATABASE) 
    conn.row_factory = sqlite3.Row
    
    return conn

def init_db():
    conn = get_db_connction()
    with open('schema.sql', 'r', encoding='utf-8') as f:
        conn.executescript(f.read())
        conn.commit()
        conn.close()
        print("Banco de dados Criado!")
        
        return conn
        
init_db()