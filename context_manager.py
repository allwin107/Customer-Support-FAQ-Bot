"""Context and session management for conversation tracking"""
import time
from typing import Dict, Optional, List
from config import Config


class Session:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.context = {}
        self.history: List[Dict] = []
        self.created_at = time.time()
        self.last_activity = time.time()
        
    def update_context(self, key: str, value):
        """Update context variable"""
        self.context[key] = value
        self.last_activity = time.time()
    
    def get_context(self, key: str, default=None):
        """Get context variable"""
        return self.context.get(key, default)
    
    def add_to_history(self, user_query: str, bot_response: str, intent: str = None):
        """Add interaction to history"""
        self.history.append({
            'timestamp': time.time(),
            'user_query': user_query,
            'bot_response': bot_response,
            'intent': intent
        })
        
        # Keep only recent history
        if len(self.history) > Config.MAX_CONTEXT_HISTORY:
            self.history = self.history[-Config.MAX_CONTEXT_HISTORY:]
        
        self.last_activity = time.time()
    
    def is_expired(self) -> bool:
        """Check if session has expired"""
        return (time.time() - self.last_activity) > Config.SESSION_TIMEOUT
    
    def reset_context(self):
        """Reset conversation context"""
        self.context = {}
        self.last_activity = time.time()


class ContextManager:
    def __init__(self):
        self.sessions: Dict[str, Session] = {}
    
    def get_session(self, session_id: str) -> Session:
        """Get or create a session"""
        # Clean expired sessions
        self._clean_expired_sessions()
        
        if session_id not in self.sessions:
            self.sessions[session_id] = Session(session_id)
        
        return self.sessions[session_id]
    
    def _clean_expired_sessions(self):
        """Remove expired sessions"""
        expired = [sid for sid, session in self.sessions.items() if session.is_expired()]
        for sid in expired:
            del self.sessions[sid]
    
    def delete_session(self, session_id: str):
        """Delete a specific session"""
        if session_id in self.sessions:
            del self.sessions[session_id]
