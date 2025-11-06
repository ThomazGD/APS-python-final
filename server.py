from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuration
DATA_DIR = 'data'
USERS_FILE = os.path.join(DATA_DIR, 'usuarios.json')

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

def load_users():
    """Load users from JSON file"""
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

def save_users(users):
    """Save users to JSON file"""
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

# API Routes
@app.route('/api/usuarios', methods=['POST'])
def criar_usuario():
    data = request.get_json()
    users = load_users()
    
    # Check if email already exists
    for user_id, user in users.items():
        if user.get('email', '').lower() == data.get('email', '').lower():
            return jsonify({'sucesso': False, 'erro': 'Email já cadastrado'}), 400
    
    # Create new user
    user_id = str(uuid.uuid4())
    users[user_id] = {
        'id': user_id,
        'nome': data.get('nome'),
        'email': data.get('email').lower(),
        'senha': data.get('senha'),  # In production, hash the password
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
    
    save_users(users)
    return jsonify({'sucesso': True, 'usuario_id': user_id, 'usuario': users[user_id]}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    users = load_users()
    
    email = data.get('email', '').lower()
    senha = data.get('senha', '')
    
    for user_id, user in users.items():
        if (user.get('email', '').lower() == email and 
            user.get('senha') == senha):
            return jsonify({
                'sucesso': True, 
                'usuario_id': user_id, 
                'usuario': user
            })
    
    return jsonify({'sucesso': False, 'erro': 'Credenciais inválidas'}), 401

if __name__ == '__main__':
    # Create initial users file if it doesn't exist
    if not os.path.exists(USERS_FILE):
        save_users({})
    
    # Run the server
    app.run(host='0.0.0.0', port=5000, debug=True)
