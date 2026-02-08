"""Main Flask application for Customer Support FAQ Bot"""
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import uuid
import os

from knowledge_base import create_default_knowledge_base
from context_manager import ContextManager
from config import Config

app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app)

# Initialize components
knowledge_base = create_default_knowledge_base()
context_manager = ContextManager()

# Analytics storage
analytics = {
    'total_queries': 0,
    'resolved_queries': 0,
    'escalations': 0,
    'intents': {}
}


@app.route('/')
def index():
    """Render chat interface"""
    return render_template('index.html')


@app.route('/admin')
def admin():
    """Render admin portal"""
    return render_template('admin.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.json
    user_query = data.get('message', '').strip()
    
    if not user_query:
        return jsonify({'error': 'Empty message'}), 400
    
    # Get or create session
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    
    session_id = session['session_id']
    user_session = context_manager.get_session(session_id)
    
    # Query knowledge base
    result = knowledge_base.query(user_query, user_session.context)
    
    # Update analytics
    analytics['total_queries'] += 1
    
    if result and result['confidence'] >= Config.MIN_CONFIDENCE_FOR_AUTO_RESPONSE:
        # High confidence response
        response = result['response']
        intent = result['intent']
        confidence = result['confidence']
        
        analytics['resolved_queries'] += 1
        analytics['intents'][intent] = analytics['intents'].get(intent, 0) + 1
        
        # Update context
        user_session.update_context('last_intent', intent)
        user_session.add_to_history(user_query, response, intent)
        
        return jsonify({
            'response': response,
            'intent': intent,
            'confidence': confidence,
            'suggestions': []
        })
    
    elif result:
        # Medium confidence - provide suggestions
        suggestions = knowledge_base.get_suggestions(user_query, user_session.context)
        
        return jsonify({
            'response': "I'm not entirely sure, but here are some related topics that might help:",
            'intent': 'clarification',
            'confidence': result['confidence'],
            'suggestions': [
                {'text': s['response'][:100] + '...', 'intent': s['intent']} 
                for s in suggestions
            ]
        })
    
    else:
        # No match - escalate
        analytics['escalations'] += 1
        
        if Config.ENABLE_HUMAN_HANDOFF:
            response = "I apologize, but I don't have an answer to that question. Let me connect you with a human agent who can better assist you."
        else:
            response = "I'm sorry, I don't have information about that. Please check our help center or contact support@yourcompany.com for assistance."
        
        user_session.add_to_history(user_query, response, 'escalation')
        
        return jsonify({
            'response': response,
            'intent': 'escalation',
            'confidence': 0.0,
            'suggestions': []
        })


@app.route('/api/reset', methods=['POST'])
def reset_session():
    """Reset conversation context"""
    if 'session_id' in session:
        session_id = session['session_id']
        user_session = context_manager.get_session(session_id)
        user_session.reset_context()
    
    return jsonify({'status': 'success', 'message': 'Context reset'})


@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get analytics data"""
    automation_rate = 0
    if analytics['total_queries'] > 0:
        automation_rate = (analytics['resolved_queries'] / analytics['total_queries']) * 100
    
    return jsonify({
        'total_queries': analytics['total_queries'],
        'resolved_queries': analytics['resolved_queries'],
        'escalations': analytics['escalations'],
        'automation_rate': round(automation_rate, 2),
        'intents': analytics['intents'],
        'active_sessions': len(context_manager.sessions)
    })


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get all FAQ categories"""
    return jsonify({
        'categories': knowledge_base.get_categories()
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
