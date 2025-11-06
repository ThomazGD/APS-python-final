# 🌱 EcoScore - Sistema de Pontuação Ambiental

Aplicativo desktop desenvolvido em Python com Tkinter para monitoramento e incentivo a hábitos sustentáveis, com sistema de pontuação e ranking.

## 📋 Índice
- [Visão Geral](#-visão-geral)
- [Funcionalidades](#-funcionalidades)
- [Estrutura do Código](#-estrutura-do-código)
- [Configuração](#-configuração)
- [Executando o Projeto](#-executando-o-projeto)
- [Documentação Detalhada](#-documentação-detalhada)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Licença](#-licença)

## 🌍 Visão Geral

O EcoScore é um sistema que incentiva práticas sustentáveis através de um sistema de pontuação. Os usuários podem registrar ações ambientais, acompanhar seu progresso e competir em rankings.

## ✨ Funcionalidades

- **Autenticação de Usuários**
  - Cadastro e login seguro
  - Recuperação de senha
  - Perfil personalizável

- **Dashboard Interativo**
  - Visão geral do score ambiental
  - Gráficos de progresso
  - Estatísticas detalhadas

- **Registro de Ações**
  - Categorias de atividades sustentáveis
  - Cálculo automático de pontos
  - Histórico completo

- **Sistema de Recompensas**
  - Níveis de conquista
  - Desafios semanais/mensais
  - Ranking global

## 🏗️ Estrutura do Código

```
APS-python-main/
├── flask_server/
│   └── app.py          # Backend (API Flask)
├── score_ambiental_client.py  # Frontend (Tkinter)
└── server.py           # Ponto de entrada do servidor
```

## ⚙️ Configuração

### Requisitos
- Python 3.7+
- Bibliotecas (instaladas automaticamente):
  - tkinter
  - requests
  - flask (para o servidor)
  - sqlite3 (banco de dados embutido)

### Instalação

1. Clone o repositório:
```bash
git clone [URL_DO_REPOSITORIO]
cd APS-python-main
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🚀 Executando o Projeto

1. Inicie o servidor:
```bash
python server.py
```

2. Em outro terminal, execute o cliente:
```bash
python score_ambiental_client.py
```

## 📚 Documentação Detalhada

### score_ambiental_client.py

#### Configurações Iniciais (Linhas 1-30)
```python
import tkinter as tk
from tkinter import ttk, messagebox, font
import requests
from datetime import datetime, timedelta

# Configurações da API
API_BASE_URL = "http://192.168.15.163:5000/api"

# Paleta de cores
COLORS = {
    'primary': '#2C3E50',     # Azul escuro
    'secondary': '#3498DB',   # Azul médio
    'success': '#2ECC71',     # Verde
    'danger': '#E74C3C',      # Vermelho
    'warning': '#F39C12',     # Laranja
    'light': '#ECF0F1',       # Cinza claro
    'dark': '#2C3E50',        # Azul escuro
    'white': '#FFFFFF',       # Branco
    'background': '#F5F7FA',  # Fundo
    'text': '#2C3E50',        # Texto
    'border': '#BDC3C7'       # Borda
}
```

#### Classe Principal (Linhas 29-1399)
A classe `ScoreAmbientalClient` gerencia toda a aplicação:

1. **Inicialização**
   - Configura a janela principal
   - Define estilos visuais
   - Inicializa variáveis de estado

2. **Métodos Principais**
   - `__init__`: Inicializa a aplicação
   - `setup_styles`: Configura o tema visual
   - `mostrar_tela_login`: Exibe a tela de login
   - `fazer_login`: Gerencia autenticação
   - `mostrar_dashboard`: Exibe o painel principal
   - `registrar_atividade`: Gerencia registro de ações
   - `atualizar_pontuacao`: Atualiza a pontuação do usuário

3. **Funcionalidades de Interface**
   - `criar_cabecalho`: Cabeçalho da aplicação
   - `criar_sidebar`: Menu lateral
   - `criar_rodape`: Rodapé da aplicação
   - `criar_card`: Componente de card reutilizável

### flask_server/app.py

#### Rotas da API
```python
from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DATABASE = 'ecoscore.db'

# Rotas de autenticação
@app.route('/api/login', methods=['POST'])
def login():
    # Implementação do login
    pass

# Rotas de usuário
@app.route('/api/usuarios', methods=['POST'])
def criar_usuario():
    # Implementação de cadastro
    pass

# Rotas de atividades
@app.route('/api/atividades', methods=['POST'])
def registrar_atividade():
    # Implementação de registro de atividade
    pass
```

## 🛠️ Tecnologias Utilizadas

- **Frontend**:
  - Tkinter para interface gráfica
  - Ttk para estilização
  - Requests para comunicação com a API

- **Backend**:
  - Flask para servidor web
  - SQLite para banco de dados
  - RESTful API

- **Ferramentas**:
  - Git para controle de versão
  - Pip para gerenciamento de pacotes

Desenvolvido com ❤️ para um mundo mais sustentável! 🌱
