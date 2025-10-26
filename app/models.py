_from app import db

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    profession = db.Column(db.String(100))
    workplace = db.Column(db.String(255))
    is_psychologist = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.now())

class Psychologist(db.Model):
    __tablename__ = 'psychologists'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    crp = db.Column(db.String(20), unique=True, nullable=False)
    specialization = db.Column(db.String(255))

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    psychologist_id = db.Column(db.Integer, db.ForeignKey('psychologists.id'), nullable=False)
    appointment_date = db.Column(db.TIMESTAMP, nullable=False)
    status = db.Column(db.String(50), default='agendado')
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.now())

class EmotionalDiary(db.Model):
    __tablename__ = 'emotional_diary'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    entry_date = db.Column(db.TIMESTAMP, server_default=db.func.now())
    content = db.Column(db.Text)
    emotion = db.Column(db.String(50))

class ChatbotInteraction(db.Model):
    __tablename__ = 'chatbot_interactions'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    interaction_date = db.Column(db.TIMESTAMP, server_default=db.func.now())
    user_message = db.Column(db.Text)
    bot_response = db.Column(db.Text)

class BlogPost(db.Model):
    __tablename__ = 'blog_posts'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(255))
    publish_date = db.Column(db.TIMESTAMP, server_default=db.func.now())
    category = db.Column(db.String(100))
    media_type = db.Column(db.String(20), default='text')
    media_url = db.Column(db.String(255))

