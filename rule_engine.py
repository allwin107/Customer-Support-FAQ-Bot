"""Rule-based engine for pattern matching and intent classification"""
import re
from typing import List, Dict, Tuple, Optional
from config import Config


class Rule:
    def __init__(self, rule_id: str, intent: str, patterns: List[str], 
                 response: str, priority: int = 0, context_required: Optional[Dict] = None):
        self.rule_id = rule_id
        self.intent = intent
        self.patterns = patterns
        self.response = response
        self.priority = priority
        self.context_required = context_required or {}
        
    def match(self, query: str, context: Dict = None) -> Tuple[bool, float]:
        """Check if query matches this rule's patterns"""
        query_lower = query.lower()
        context = context or {}
        
        # Check context requirements
        if self.context_required:
            for key, value in self.context_required.items():
                if context.get(key) != value:
                    return False, 0.0
        
        # Pattern matching
        max_score = 0.0
        for pattern in self.patterns:
            score = self._calculate_match_score(query_lower, pattern.lower())
            max_score = max(max_score, score)
            
        return max_score >= Config.CONFIDENCE_THRESHOLD, max_score
    
    def _calculate_match_score(self, query: str, pattern: str) -> float:
        """Calculate match score between query and pattern"""
        # Exact match
        if query == pattern:
            return 1.0
        
        # Regex pattern match
        if pattern.startswith('regex:'):
            regex_pattern = pattern[6:]
            if re.search(regex_pattern, query):
                return 0.95
        
        # Keyword matching
        pattern_words = set(pattern.split())
        query_words = set(query.split())
        
        if not pattern_words:
            return 0.0
        
        # Calculate overlap
        common_words = pattern_words.intersection(query_words)
        score = len(common_words) / len(pattern_words)
        
        # Bonus for word order preservation
        if score > 0 and pattern in query:
            score = min(score + 0.2, 1.0)
        
        return score


class RuleEngine:
    def __init__(self):
        self.rules: List[Rule] = []
        
    def add_rule(self, rule: Rule):
        """Add a rule to the engine"""
        self.rules.append(rule)
        # Sort by priority (higher first)
        self.rules.sort(key=lambda r: r.priority, reverse=True)
    
    def match_query(self, query: str, context: Dict = None) -> List[Dict]:
        """Match query against all rules and return ranked results"""
        matches = []
        
        for rule in self.rules:
            is_match, confidence = rule.match(query, context)
            if is_match:
                matches.append({
                    'rule_id': rule.rule_id,
                    'intent': rule.intent,
                    'response': rule.response,
                    'confidence': confidence,
                    'priority': rule.priority
                })
        
        # Sort by confidence then priority
        matches.sort(key=lambda m: (m['confidence'], m['priority']), reverse=True)
        return matches
    
    def get_best_match(self, query: str, context: Dict = None) -> Optional[Dict]:
        """Get the best matching rule for a query"""
        matches = self.match_query(query, context)
        return matches[0] if matches else None
    
    def get_suggestions(self, query: str, context: Dict = None) -> List[Dict]:
        """Get top N suggestions for a query"""
        matches = self.match_query(query, context)
        return matches[:Config.MAX_SUGGESTIONS]
