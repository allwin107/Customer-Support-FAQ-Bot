"""Configuration settings for the FAQ Bot"""

class Config:
    # Rule Engine Settings
    CONFIDENCE_THRESHOLD = 0.6
    MAX_SUGGESTIONS = 3
    
    # Session Settings
    SESSION_TIMEOUT = 1800  # 30 minutes
    
    # Context Settings
    MAX_CONTEXT_HISTORY = 10
    
    # Fallback Settings
    ENABLE_HUMAN_HANDOFF = True
    MIN_CONFIDENCE_FOR_AUTO_RESPONSE = 0.7
    
    # Analytics
    ENABLE_ANALYTICS = True
    LOG_CONVERSATIONS = True
