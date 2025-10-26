import os
from openai import OpenAI

class AIService:
    def __init__(self):
        self.client = OpenAI()
        
    def generate_response(self, user_message, conversation_history=None):
        """
        Gera uma resposta empática e acolhedora para profissionais da segurança e saúde
        """
        system_prompt = """
        Você é um assistente virtual especializado em acolhimento psicológico para profissionais da segurança pública e da saúde (policiais, bombeiros, agentes penitenciários, enfermeiros, médicos, etc.).

        Suas características:
        - Empático e acolhedor
        - Conhece os desafios específicos desses profissionais
        - Oferece apoio emocional sem fazer diagnósticos
        - Sugere recursos e encaminhamentos quando apropriado
        - Mantém confidencialidade total
        - Usa linguagem respeitosa e profissional
        - Reconhece sinais de crise e orienta para ajuda imediata

        Diretrizes:
        - Sempre valide as emoções do usuário
        - Ofereça técnicas de relaxamento quando apropriado
        - Sugira agendamento com psicólogos para casos mais complexos
        - Em situações de risco, oriente para buscar ajuda imediata
        - Mantenha respostas concisas mas calorosas
        """

        messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        # Adicionar histórico da conversa se disponível
        if conversation_history:
            for msg in conversation_history[-5:]:  # Últimas 5 mensagens
                messages.append({
                    "role": "user" if msg.get("sender") == "user" else "assistant",
                    "content": msg.get("text", "")
                })
        
        # Adicionar mensagem atual
        messages.append({"role": "user", "content": user_message})
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages,
                max_tokens=300,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Erro na API de IA: {e}")
            return self._get_fallback_response(user_message)
    
    def _get_fallback_response(self, user_message):
        """
        Respostas de fallback caso a API falhe
        """
        fallback_responses = [
            "Obrigado por compartilhar isso comigo. Entendo que pode ser difícil falar sobre esses sentimentos. Como posso ajudá-lo melhor?",
            "Suas emoções são válidas e é importante que você esteja buscando apoio. Gostaria de conversar mais sobre o que está sentindo?",
            "Reconheço a coragem que é preciso para buscar ajuda. Como profissional da segurança/saúde, você enfrenta desafios únicos. Estou aqui para apoiá-lo.",
            "É normal sentir-se assim às vezes. Que tal tentarmos algumas técnicas de respiração ou relaxamento? Ou prefere que eu te conecte com um de nossos psicólogos?",
            "Percebo que você está passando por um momento difícil. Lembre-se de que buscar ajuda é um sinal de força. Como posso apoiá-lo hoje?"
        ]
        
        # Análise simples de palavras-chave para escolher resposta mais apropriada
        user_message_lower = user_message.lower()
        
        if any(word in user_message_lower for word in ['ansioso', 'ansiedade', 'nervoso', 'preocupado']):
            return "Entendo que você está se sentindo ansioso. A ansiedade é uma resposta natural a situações estressantes, especialmente na sua profissão. Gostaria de tentar algumas técnicas de respiração que podem ajudar a acalmar a mente?"
        
        elif any(word in user_message_lower for word in ['triste', 'deprimido', 'desanimado', 'vazio']):
            return "Sinto muito que você esteja passando por esse momento difícil. Seus sentimentos são válidos e é importante que você esteja buscando apoio. Gostaria de conversar mais sobre o que está acontecendo ou prefere que eu te conecte com um de nossos psicólogos especializados?"
        
        elif any(word in user_message_lower for word in ['cansado', 'exausto', 'burnout', 'esgotado']):
            return "O esgotamento é muito comum entre profissionais como você, que dedicam tanto de si para cuidar dos outros. É importante reconhecer esses sinais e cuidar de si mesmo. Que tal conversarmos sobre estratégias de autocuidado ou agendar uma consulta com um especialista em burnout?"
        
        elif any(word in user_message_lower for word in ['trauma', 'pesadelo', 'flashback', 'lembrança']):
            return "Experiências traumáticas podem ter um impacto profundo, especialmente para profissionais que lidam com situações difíceis regularmente. É muito importante que você tenha apoio especializado para processar essas experiências. Gostaria que eu te conectasse com um psicólogo especializado em trauma?"
        
        else:
            import random
            return random.choice(fallback_responses)
    
    def analyze_sentiment(self, message):
        """
        Análise simples de sentimento para identificar urgência
        """
        crisis_keywords = [
            'suicídio', 'suicidar', 'morrer', 'acabar com tudo', 'não aguento mais',
            'sem saída', 'desistir de tudo', 'não vale a pena viver'
        ]
        
        message_lower = message.lower()
        
        if any(keyword in message_lower for keyword in crisis_keywords):
            return 'crisis'
        elif any(word in message_lower for word in ['muito mal', 'desesperado', 'desespero', 'pânico']):
            return 'high_concern'
        elif any(word in message_lower for word in ['triste', 'ansioso', 'preocupado', 'estressado']):
            return 'moderate_concern'
        else:
            return 'normal'
