from flask import Flask, request, jsonify, make_response
from flask_cors import CORS
from datetime import datetime
import uuid
import json
import os
import atexit

app = Flask(__name__)
CORS(app)  # Habilita CORS para todas as rotas

# Configurações
DATA_DIR = 'data'
USERS_FILE = os.path.join(DATA_DIR, 'usuarios_db.json')
os.makedirs(DATA_DIR, exist_ok=True)

# Banco de dados em memória
usuarios_db = {}

def carregar_dados():
    """Carrega os dados do arquivo JSON para a memória"""
    global usuarios_db
    try:
        if os.path.exists(USERS_FILE):
            with open(USERS_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, dict):
                    usuarios_db = data
                    print(f"Dados carregados com sucesso: {len(usuarios_db)} usuários")
                else:
                    print("Formato de dados inválido no arquivo. Iniciando com banco vazio.")
                    usuarios_db = {}
        else:
            print("Arquivo de dados não encontrado. Iniciando com banco vazio.")
            usuarios_db = {}
    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar JSON: {e}")
        usuarios_db = {}
    except Exception as e:
        print(f"Erro inesperado ao carregar dados: {e}")
        usuarios_db = {}

def salvar_dados():
    """Salva os dados da memória para o arquivo JSON"""
    try:
        # Garante que o diretório existe
        os.makedirs(DATA_DIR, exist_ok=True)
        
        # Cria uma cópia dos dados para serialização segura
        dados_para_salvar = {}
        for user_id, user_data in usuarios_db.items():
            # Cria uma cópia do dicionário para evitar modificar o original
            dados_para_salvar[user_id] = user_data.copy()
        
        with open(USERS_FILE, 'w', encoding='utf-8') as f:
            json.dump(dados_para_salvar, f, ensure_ascii=False, indent=2, default=str)
        
        print(f"Dados salvos com sucesso: {len(usuarios_db)} usuários")
        return True
    except Exception as e:
        print(f"Erro ao salvar dados: {e}")
        import traceback
        traceback.print_exc()
        return False

def get_novo_usuario(dados):
    """Retorna um dicionário com a estrutura de um novo usuário"""
    return {
        'id': str(uuid.uuid4()),
        'nome': dados.get('nome', 'Usuário'),
        'email': dados.get('email', '').lower(),
        'senha': dados.get('senha', ''),
        'nivel': 1,
        'pontuacao_total': 0,
        'categorias': {
            'Água': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Energia': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Mobilidade': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Alimentação': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Resíduos': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Bem-estar': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Consumo Consciente': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Educação Ambiental': {'pontos': 0, 'meta': 100, 'nivel': 1},
            'Tecnologia Verde': {'pontos': 0, 'meta': 100, 'nivel': 1}
        },
        'historico': [],
        'termos_aprendidos': {},
        'data_criacao': datetime.now().isoformat()
    }

# Rotas da API
@app.route('/api/usuarios', methods=['POST'])
def criar_usuario():
    """Cria um novo usuário"""
    dados = request.get_json()
    
    # Verifica se o email já está cadastrado
    for usuario in usuarios_db.values():
        if usuario.get('email', '').lower() == dados.get('email', '').lower():
            return jsonify({'sucesso': False, 'erro': 'Email já cadastrado'}), 400
    
    # Cria um novo usuário
    novo_usuario = get_novo_usuario(dados)
    user_id = novo_usuario['id']
    usuarios_db[user_id] = novo_usuario
    
    return jsonify({'sucesso': True, 'usuario_id': user_id, 'usuario': novo_usuario}), 201

@app.route('/api/login', methods=['POST'])
def login():
    """Autentica um usuário"""
    dados = request.get_json()
    
    email = dados.get('email', '').lower()
    senha = dados.get('senha', '')
    
    for user_id, usuario in usuarios_db.items():
        if (usuario.get('email', '').lower() == email and 
            usuario.get('senha') == senha):  # Em produção, use verificação de hash
            return jsonify({'sucesso': True, 'usuario_id': user_id, 'usuario': usuario})
    
    return jsonify({'sucesso': False, 'erro': 'Credenciais inválidas'}), 401

@app.route('/api/usuarios/<user_id>', methods=['GET'])
def obter_usuario(user_id):
    """Obtém os dados de um usuário específico"""
    if user_id in usuarios_db:
        return jsonify(usuarios_db[user_id])
    return jsonify({'erro': 'Usuário não encontrado'}), 404

@app.route('/api/usuarios/<user_id>', methods=['PUT'])
def atualizar_usuario(user_id):
    """Atualiza os dados de um usuário"""
    if user_id not in usuarios_db:
        return jsonify({'erro': 'Usuário não encontrado'}), 404
    
    dados = request.get_json()
    
    # Atualiza apenas os campos fornecidos
    for key, value in dados.items():
        if key in ['nome', 'email', 'senha', 'nivel', 'pontuacao_total']:
            usuarios_db[user_id][key] = value
        elif key == 'categorias':
            for cat_nome, cat_dados in value.items():
                if cat_nome in usuarios_db[user_id]['categorias']:
                    usuarios_db[user_id]['categorias'][cat_nome].update(cat_dados)
        elif key == 'historico':
            usuarios_db[user_id]['historico'] = value
        elif key == 'termos_aprendidos':
            usuarios_db[user_id]['termos_aprendidos'] = value
    
    return jsonify(usuarios_db[user_id])

@app.route('/api/ranking', methods=['GET'])
def obter_ranking():
    """Retorna o ranking de usuários ordenado por pontuação"""
    # Cria uma lista de usuários com informações para o ranking
    ranking = []
    for user_id, usuario in usuarios_db.items():
        ranking.append({
            'id': user_id,
            'nome': usuario['nome'],
            'nivel': usuario['nivel'],
            'pontuacao_total': usuario['pontuacao_total']
        })
    
    # Ordena por pontuação total (decrescente)
    ranking.sort(key=lambda x: x['pontuacao_total'], reverse=True)
    
    # Adiciona a posição no ranking
    for i, user in enumerate(ranking, 1):
        user['posicao'] = i
    
    return jsonify(ranking)

@app.route('/api/usuarios/<user_id>/atividades', methods=['POST'])
def adicionar_atividade(user_id):
    """Adiciona uma nova atividade ao histórico do usuário"""
    if user_id not in usuarios_db:
        return jsonify({'erro': 'Usuário não encontrado'}), 404
    
    dados = request.get_json()
    categoria = dados.get('categoria')
    descricao = dados.get('descricao', '')
    pontos = dados.get('pontos', 0)
    
    # Adiciona a atividade ao histórico
    nova_atividade = {
        'id': str(uuid.uuid4()),
        'data': datetime.now().isoformat(),
        'categoria': categoria,
        'descricao': descricao,
        'pontos': pontos
    }
    
    usuarios_db[user_id]['historico'].append(nova_atividade)
    
    # Atualiza a pontuação da categoria e total
    if categoria in usuarios_db[user_id]['categorias']:
        usuarios_db[user_id]['categorias'][categoria]['pontos'] += pontos
        usuarios_db[user_id]['pontuacao_total'] += pontos
        
        # Verifica se subiu de nível
        cat_info = usuarios_db[user_id]['categorias'][categoria]
        if cat_info['pontos'] >= cat_info['meta']:
            cat_info['nivel'] += 1
            cat_info['meta'] *= 2  # Dobra a meta para o próximo nível
    
    return jsonify(nova_atividade), 201

@app.route('/api/usuarios/<user_id>/historico', methods=['GET'])
def obter_historico(user_id):
    """Obtém o histórico de atividades de um usuário"""
    if user_id not in usuarios_db:
        return jsonify({'erro': 'Usuário não encontrado'}), 404
    
    return jsonify(usuarios_db[user_id]['historico'])

@app.route('/api/usuarios/<user_id>/termos', methods=['POST'])
def atualizar_termos(user_id):
    """Atualiza os termos aprendidos pelo usuário"""
    if user_id not in usuarios_db:
        return jsonify({'erro': 'Usuário não encontrado'}), 404
    
    dados = request.get_json()
    termo = dados.get('termo')
    aprendido = dados.get('aprendido', True)
    
    if not termo:
        return jsonify({'erro': 'Termo não especificado'}), 400
    
    if 'termos_aprendidos' not in usuarios_db[user_id]:
        usuarios_db[user_id]['termos_aprendidos'] = {}
    
    usuarios_db[user_id]['termos_aprendidos'][termo] = {
        'aprendido': aprendido,
        'data': datetime.now().isoformat()
    }
    
    return jsonify({'sucesso': True})

@app.route('/api/health', methods=['GET'])
def health_check():
    """Endpoint de verificação de saúde do servidor"""
    return jsonify({'status': 'ok', 'hora': datetime.now().isoformat()})

# Carrega os dados ao iniciar o módulo
carregar_dados()

# Configura para salvar os dados ao encerrar
atexit.register(salvar_dados)

# Função para forçar o salvamento dos dados
def salvar_dados_agora():
    print("Salvando dados agora...")
    salvar_dados()

if __name__ == '__main__':
    # Inicia o servidor
    print(f"Servidor iniciado em http://127.0.0.1:5000")
    print(f"Dados serão salvos em: {os.path.abspath(USERS_FILE)}")
    print(f"Usuários carregados: {len(usuarios_db)}")
    
    # Desativa o reloader para evitar múltiplas instâncias
    app.run(debug=True, use_reloader=False, port=5000)
