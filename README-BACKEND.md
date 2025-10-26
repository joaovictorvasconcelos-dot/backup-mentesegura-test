# Mente Segura - Backend (API Flask)

## 🚀 **Visão Geral**

API RESTful desenvolvida em Flask para a plataforma Mente Segura. Oferece endpoints para autenticação, chatbot com IA, agendamentos, blog e administração.

## 🛠️ **Tecnologias**

- **Flask** - Framework web
- **SQLAlchemy** - ORM para banco de dados
- **PostgreSQL** - Banco de dados
- **OpenAI API** - Inteligência artificial
- **JWT** - Autenticação
- **Docker** - Containerização

## 📋 **Pré-requisitos**

- Python 3.9+
- PostgreSQL
- Chave da API OpenAI

## ⚡ **Instalação Rápida**

### 1. **Configurar ambiente:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 2. **Instalar dependências:**
```bash
pip install -r requirements.txt
```

### 3. **Configurar variáveis de ambiente:**
```bash
cp .env.example .env
# Edite o .env com suas configurações
```

### 4. **Executar:**
```bash
python app.py
```

## 🔧 **Configuração do .env**

```env
SECRET_KEY="sua-chave-secreta-aqui"
DATABASE_URL="postgresql://user:password@localhost/mentesegura"
OPENAI_API_KEY="sua-chave-openai-aqui"
```

## 🐳 **Docker (Alternativo)**

```bash
docker build -t mente-segura-backend .
docker run -p 5000:5000 mente-segura-backend
```

## 📡 **Endpoints Principais**

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/register` | Cadastro de usuário |
| POST | `/api/login` | Login |
| POST | `/api/chatbot` | Interação com IA |
| GET/POST | `/api/appointments` | Agendamentos |
| GET | `/api/blog` | Posts do blog |
| POST | `/api/diary` | Diário emocional |
| GET | `/api/admin/stats` | Estatísticas |

## 🔒 **Segurança**

- Senhas criptografadas com Werkzeug
- Autenticação JWT
- Análise de sentimento para detecção de crise
- Validação de entrada de dados

## 🧠 **IA e Chatbot**

O sistema utiliza a OpenAI API para:
- Respostas empáticas contextualizadas
- Detecção de situações de crise
- Sugestões baseadas no sentimento
- Histórico de conversas

## 📊 **Banco de Dados**

Modelos principais:
- **User** - Usuários da plataforma
- **ChatbotInteraction** - Conversas com IA
- **Appointment** - Agendamentos
- **EmotionalDiary** - Diário emocional
- **BlogPost** - Conteúdo educativo

## 🚀 **Deploy**

### Heroku:
```bash
git init
heroku create mente-segura-api
git push heroku main
```

### AWS/GCP:
Use o Dockerfile incluído para deploy em containers.

## 📞 **Suporte**

- Documentação completa em `/docs`
- Logs disponíveis em desenvolvimento
- Monitoramento de saúde em `/health`

**API rodando em:** `http://localhost:5000`
