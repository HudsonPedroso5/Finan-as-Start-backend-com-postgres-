from flask import Flask, request, jsonify, send_from_directory
# Importa o Flask e utilitários para requisições e respostas JSON
from flask_sqlalchemy import SQLAlchemy
# Importa o Flask-SQLAlchemy para facilitar uso do SQLAlchemy com Flask
from werkzeug.security import generate_password_hash, check_password_hash
# Importa funções para gerar e verificar hash de senhas (segurança)
import os
# Importa os para ler variáveis de ambiente (opcional)
import sys
# Importa sys para permitir encerrar o programa com mensagem clara

# Cria a aplicação Flask
app = Flask(__name__)

# Configuração da string de conexão com PostgreSQL.
# Substitua abaixo com seus próprios dados ou exporte a variável de ambiente DATABASE_URL.
# Exemplo de formato: postgresql://username:password@localhost:5432/dbname
# IMPORTANTE: Nunca coloque a senha direto no código! Use a variável de ambiente DATABASE_URL
DATABASE_URL = os.environ.get('DATABASE_URL') or 'postgresql://postgres:hudson5565@localhost:5565/financas_db'
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL

# Desabilita o recurso de rastreamento de modificações do SQLAlchemy (evita warnings)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializa a extensão do banco de dados
db = SQLAlchemy(app)


# Define o modelo Usuario que será mapeado para a tabela "usuario" no PostgreSQL
class Usuario(db.Model):
    # Coluna inteira como chave primária autoincremental
    id = db.Column(db.Integer, primary_key=True)
    # Nome do usuário (string, não nulo)
    nome = db.Column(db.String(120), nullable=False)
    # Email do usuário (string, único, não nulo)
    email = db.Column(db.String(120), unique=True, nullable=False)
    # Armazena o hash da senha (não a senha em texto claro)
    # Usa Text para suportar hashes mais longos (bcrypt, scrypt, argon2, etc.)
    senha_hash = db.Column(db.Text, nullable=False)

    # Representação útil para depuração
    def __repr__(self):
        return f'<Usuario {self.email}>'


# Rota para cadastro de usuário
@app.route('/cadastro', methods=['POST'])
def cadastro():
    # Lê o corpo da requisição como JSON
    data = request.get_json()
    # Se não vier JSON, retorna erro
    if not data:
        return jsonify({'erro': 'JSON inválido ou ausente'}), 400

    # Extrai campos esperados do JSON: nome, email, senha
    nome = data.get('nome')
    email = data.get('email')
    senha = data.get('senha')

    # Validação simples: todos os campos são obrigatórios
    if not nome or not email or not senha:
        return jsonify({'erro': 'nome, email e senha são obrigatórios'}), 400

    # Verifica se já existe um usuário com o mesmo email
    existente = Usuario.query.filter_by(email=email).first()
    if existente:
        return jsonify({'erro': 'Usuário com esse email já existe'}), 409

    # Gera o hash seguro da senha (usa algoritmo PBKDF2 por padrão)
    senha_cripto = generate_password_hash(senha)

    # Cria a instância do usuário
    novo_usuario = Usuario(nome=nome, email=email, senha_hash=senha_cripto)

    # Adiciona ao session do SQLAlchemy e faz commit para salvar no banco
    db.session.add(novo_usuario)
    db.session.commit()

    # Retorna mensagem de sucesso (201 Created)
    return jsonify({'mensagem': 'Cadastro realizado com sucesso!'}), 201


# Rota para login de usuário
@app.route('/login', methods=['POST'])
def login():
    # Lê o corpo como JSON
    data = request.get_json()
    if not data:
        return jsonify({'erro': 'JSON inválido ou ausente'}), 400

    # Extrai email e senha do JSON
    email = data.get('email')
    senha = data.get('senha')

    # Validação básica
    if not email or not senha:
        return jsonify({'erro': 'email e senha são obrigatórios'}), 400

    # Tenta buscar o usuário no banco pelo email
    usuario = Usuario.query.filter_by(email=email).first()

    # Se não existe usuário ou a senha não bate, retorna erro 401
    if not usuario or not check_password_hash(usuario.senha_hash, senha):
        return jsonify({'erro': 'Email ou senha inválidos'}), 401

    # Se chegou aqui, login bem sucedido
    return jsonify({'mensagem': 'Login realizado com sucesso!'}), 200


# Rota para a página inicial HTML
@app.route('/', methods=['GET'])
def homepage():
    return send_from_directory('.', 'index.html')


# Rota para servir arquivos HTML e static assets usados pela interface
@app.route('/<path:filename>', methods=['GET'])
def static_files(filename):
    if filename.endswith('.html'):
        return send_from_directory('.', filename)
    if filename.startswith('assets/'):
        return send_from_directory('.', filename)
    return jsonify({'erro': 'Página não encontrada'}), 404


# Ponto de entrada da aplicação
if __name__ == '__main__':
    # Cria as tabelas no banco (se não existirem). Importante: o banco PostgreSQL
    # deve existir; o SQLAlchemy cria apenas as tabelas.
    try:
        with app.app_context():
            db.create_all()
            # Tenta ajustar a coluna senha_hash caso a tabela já exista com tamanho pequeno
            try:
                from sqlalchemy import text
                # ALTER TABLE para converter a coluna para TEXT — ignora se não suportado
                db.session.execute(text("ALTER TABLE usuario ALTER COLUMN senha_hash TYPE text"))
                db.session.commit()
            except Exception:
                # Se der erro (por exemplo coluna já é TEXT ou permissão), ignoramos
                db.session.rollback()
    except Exception as exc:
        print('Erro ao conectar ao banco PostgreSQL:')
        print(exc)
        print('\nVerifique se:')
        print('- O PostgreSQL está rodando em localhost:5432')
        print('- A URL de conexão está correta no app.py ou na variável DATABASE_URL')
        print('- O banco de dados especificado já existe no PostgreSQL')
        sys.exit(1)

    # Executa o servidor Flask em modo debug (apenas para desenvolvimento)
    app.run(debug=True)
