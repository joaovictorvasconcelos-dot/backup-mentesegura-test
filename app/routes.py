from app import app, db
from app.models import User, Psychologist, Appointment, EmotionalDiary, ChatbotInteraction, BlogPost
from flask import request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import datetime
import os

@app.route('/')
def index():
    return jsonify({'message': 'API Mente Segura no ar!'})

# Rotas de autenticação
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Verificar se o usuário já existe
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'E-mail já cadastrado'}), 400
    
    # Criar novo usuário
    hashed_password = generate_password_hash(data['password'])
    new_user = User(
        name=data['name'],
        email=data['email'],
        password=hashed_password,
        profession=data.get('profession'),
        workplace=data.get('workplace')
    )
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({'message': 'Usuário criado com sucesso'}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if user and check_password_hash(user.password, data['password']):
        token = jwt.encode({
            'user_id': user.id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }, app.config['SECRET_KEY'])
        
        return jsonify({'token': token, 'user': {
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'profession': user.profession,
            'is_psychologist': user.is_psychologist
        }})
    
    return jsonify({'message': 'Credenciais inválidas'}), 401

# Rotas de agendamento
@app.route('/api/appointments', methods=['GET'])
def get_appointments():
    appointments = Appointment.query.all()
    return jsonify([{
        'id': apt.id,
        'user_id': apt.user_id,
        'psychologist_id': apt.psychologist_id,
        'appointment_date': apt.appointment_date.isoformat(),
        'status': apt.status
    } for apt in appointments])

@app.route('/api/appointments', methods=['POST'])
def create_appointment():
    data = request.get_json()
    new_appointment = Appointment(
        user_id=data['user_id'],
        psychologist_id=data['psychologist_id'],
        appointment_date=datetime.datetime.fromisoformat(data['appointment_date']),
        status='agendado'
    )
    
    db.session.add(new_appointment)
    db.session.commit()
    
    return jsonify({'message': 'Agendamento criado com sucesso'}), 201

# Rotas do chatbot
@app.route('/api/chatbot', methods=['POST'])
def chatbot_interaction():
    from app.ai_service import AIService
    
    data = request.get_json()
    user_message = data['message']
    user_id = data.get('user_id')
    
    # Inicializar serviço de IA
    ai_service = AIService()
    
    # Buscar histórico recente da conversa
    recent_interactions = []
    if user_id:
        recent_interactions = ChatbotInteraction.query.filter_by(user_id=user_id)\
            .order_by(ChatbotInteraction.interaction_date.desc())\
            .limit(5).all()
        recent_interactions = [
            {"sender": "user", "text": interaction.user_message} for interaction in reversed(recent_interactions)
        ] + [
            {"sender": "bot", "text": interaction.bot_response} for interaction in reversed(recent_interactions)
        ]
    
    # Gerar resposta com IA
    bot_response = ai_service.generate_response(user_message, recent_interactions)
    
    # Analisar sentimento para identificar casos de crise
    sentiment = ai_service.analyze_sentiment(user_message)
    
    # Adicionar aviso em casos de crise
    if sentiment == 'crisis':
        bot_response += "\n\n⚠️ IMPORTANTE: Se você está pensando em se machucar, procure ajuda imediata. Ligue para o CVV (188) ou vá ao hospital mais próximo. Você não está sozinho."
    elif sentiment == 'high_concern':
        bot_response += "\n\nSe você precisar de apoio imediato, não hesite em procurar ajuda profissional. Posso agendar uma consulta urgente para você."
    
    # Salvar interação no banco
    interaction = ChatbotInteraction(
        user_id=user_id,
        user_message=user_message,
        bot_response=bot_response
    )
    
    db.session.add(interaction)
    db.session.commit()
    
    return jsonify({
        'response': bot_response,
        'sentiment': sentiment,
        'suggestions': get_suggestions_based_on_sentiment(sentiment)
    })

def get_suggestions_based_on_sentiment(sentiment):
    """Retorna sugestões baseadas no sentimento detectado"""
    if sentiment == 'crisis':
        return [
            "Agendar consulta de emergência",
            "Contatar CVV (188)",
            "Técnicas de respiração para crise"
        ]
    elif sentiment == 'high_concern':
        return [
            "Agendar consulta prioritária",
            "Exercícios de relaxamento",
            "Conversar com colega de confiança"
        ]
    elif sentiment == 'moderate_concern':
        return [
            "Agendar consulta",
            "Técnicas de mindfulness",
            "Ler artigos sobre autocuidado"
        ]
    else:
        return [
            "Explorar recursos educativos",
            "Manter diário emocional",
            "Participar de grupos de apoio"
        ]

# Rotas do blog
@app.route('/api/blog', methods=['GET'])
def get_blog_posts():
    posts = BlogPost.query.order_by(BlogPost.publish_date.desc()).all()
    return jsonify([{
        'id': post.id,
        'title': post.title,
        'content': post.content[:200] + '...',  # Preview
        'author': post.author,
        'publish_date': post.publish_date.isoformat(),
        'category': post.category,
        'media_type': post.media_type
    } for post in posts])

@app.route('/api/blog/<int:post_id>', methods=['GET'])
def get_blog_post(post_id):
    post = BlogPost.query.get_or_404(post_id)
    return jsonify({
        'id': post.id,
        'title': post.title,
        'content': post.content,
        'author': post.author,
        'publish_date': post.publish_date.isoformat(),
        'category': post.category,
        'media_type': post.media_type,
        'media_url': post.media_url
    })

# Rotas do diário emocional
@app.route('/api/diary', methods=['POST'])
def create_diary_entry():
    data = request.get_json()
    entry = EmotionalDiary(
        user_id=data['user_id'],
        content=data['content'],
        emotion=data.get('emotion')
    )
    
    db.session.add(entry)
    db.session.commit()
    
    return jsonify({'message': 'Entrada do diário salva com sucesso'}), 201

@app.route('/api/diary/<int:user_id>', methods=['GET'])
def get_diary_entries(user_id):
    entries = EmotionalDiary.query.filter_by(user_id=user_id).order_by(EmotionalDiary.entry_date.desc()).all()
    return jsonify([{
        'id': entry.id,
        'content': entry.content,
        'emotion': entry.emotion,
        'entry_date': entry.entry_date.isoformat()
    } for entry in entries])

# Rotas administrativas
@app.route('/api/admin/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([{
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'profession': user.profession,
        'workplace': user.workplace,
        'is_psychologist': user.is_psychologist,
        'created_at': user.created_at.isoformat()
    } for user in users])

@app.route('/api/admin/stats', methods=['GET'])
def get_stats():
    total_users = User.query.count()
    total_appointments = Appointment.query.count()
    total_interactions = ChatbotInteraction.query.count()
    
    return jsonify({
        'total_users': total_users,
        'total_appointments': total_appointments,
        'total_interactions': total_interactions
    })

