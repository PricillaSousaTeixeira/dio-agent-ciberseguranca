
import sqlite3

# Criar ou conectar ao banco de dados
conexao = sqlite3.connect("usuarios.db")
cursor = conexao.cursor()

# Criar a tabela de usuários
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    username TEXT,
    password TEXT
)
""")

# Cadastrar usuários de teste
cursor.execute("""
INSERT INTO usuarios (username, password)
SELECT 'admin', '123456'
WHERE NOT EXISTS (
    SELECT 1 FROM usuarios WHERE username = 'admin'
)

""")

conexao.commit()


def login(usuario, senha):
    consulta = """
    SELECT username FROM usuarios
    WHERE username = ?
    AND password = ?
    """

    try:
        cursor.execute(consulta, (usuario, senha))
        resultado = cursor.fetchone()

        if resultado:
            print("\nLogin realizado com sucesso!")
            return True
        else:
            print("\nUsuário ou senha incorretos.")
            
            return False

    except sqlite3.Error:
        print("\nOcorreu um erro ao processar o login.")
        return False

    
# Solicitar dados ao usuário
usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")

login(usuario, senha)

# Encerrar conexão
conexao.close()
