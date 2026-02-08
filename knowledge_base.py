"""Knowledge base management for FAQ rules"""
import json
from typing import List, Dict
from rule_engine import Rule, RuleEngine


class KnowledgeBase:
    def __init__(self):
        self.rule_engine = RuleEngine()
        self.categories = {}
        
    def load_from_dict(self, data: Dict):
        """Load rules from dictionary"""
        for category, rules in data.items():
            self.categories[category] = []
            for rule_data in rules:
                rule = Rule(
                    rule_id=rule_data['id'],
                    intent=rule_data['intent'],
                    patterns=rule_data['patterns'],
                    response=rule_data['response'],
                    priority=rule_data.get('priority', 0),
                    context_required=rule_data.get('context_required')
                )
                self.rule_engine.add_rule(rule)
                self.categories[category].append(rule.rule_id)
    
    def load_from_file(self, filepath: str):
        """Load rules from JSON file"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.load_from_dict(data)
    
    def save_to_file(self, filepath: str):
        """Save rules to JSON file"""
        data = {}
        for category, rule_ids in self.categories.items():
            data[category] = []
            for rule in self.rule_engine.rules:
                if rule.rule_id in rule_ids:
                    data[category].append({
                        'id': rule.rule_id,
                        'intent': rule.intent,
                        'patterns': rule.patterns,
                        'response': rule.response,
                        'priority': rule.priority,
                        'context_required': rule.context_required
                    })
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def add_rule(self, category: str, rule: Rule):
        """Add a new rule to the knowledge base"""
        if category not in self.categories:
            self.categories[category] = []
        
        self.categories[category].append(rule.rule_id)
        self.rule_engine.add_rule(rule)
    
    def get_categories(self) -> List[str]:
        """Get all categories"""
        return list(self.categories.keys())
    
    def query(self, user_query: str, context: Dict = None):
        """Query the knowledge base"""
        return self.rule_engine.get_best_match(user_query, context)
    
    def get_suggestions(self, user_query: str, context: Dict = None):
        """Get multiple suggestions"""
        return self.rule_engine.get_suggestions(user_query, context)


def create_default_knowledge_base() -> KnowledgeBase:
    """Create a knowledge base with default FAQ rules"""
    kb = KnowledgeBase()
    
    default_rules = {
        "billing": [
            {
                "id": "bill_001",
                "intent": "payment_methods",
                "patterns": [
                    "what payment methods do you accept",
                    "how can i pay",
                    "payment options",
                    "accepted payment"
                ],
                "response": "We accept credit cards (Visa, MasterCard, American Express), PayPal, and bank transfers. You can manage your payment methods in your account settings.",
                "priority": 10
            },
            {
                "id": "bill_002",
                "intent": "refund_policy",
                "patterns": [
                    "refund policy",
                    "can i get a refund",
                    "how to get refund",
                    "money back"
                ],
                "response": "We offer a 30-day money-back guarantee. To request a refund, please contact our support team with your order number. Refunds are processed within 5-7 business days.",
                "priority": 10
            },
            {
                "id": "bill_003",
                "intent": "invoice",
                "patterns": [
                    "where is my invoice",
                    "download invoice",
                    "get receipt",
                    "billing statement"
                ],
                "response": "You can download your invoices from your account dashboard under 'Billing History'. If you need assistance, please provide your order number.",
                "priority": 8
            }
        ],
        "account": [
            {
                "id": "acc_001",
                "intent": "reset_password",
                "patterns": [
                    "forgot password",
                    "reset password",
                    "can't login",
                    "password not working"
                ],
                "response": "To reset your password, click 'Forgot Password' on the login page. You'll receive a reset link via email. If you don't receive it within 5 minutes, check your spam folder.",
                "priority": 10
            },
            {
                "id": "acc_002",
                "intent": "update_email",
                "patterns": [
                    "change email",
                    "update email address",
                    "modify email"
                ],
                "response": "To update your email address, go to Account Settings > Profile > Email. You'll need to verify the new email address before the change takes effect.",
                "priority": 8
            },
            {
                "id": "acc_003",
                "intent": "delete_account",
                "patterns": [
                    "delete account",
                    "close account",
                    "remove my account",
                    "cancel account"
                ],
                "response": "To delete your account, go to Account Settings > Privacy > Delete Account. Please note this action is permanent and cannot be undone. All your data will be removed within 30 days.",
                "priority": 9
            }
        ],
        "technical": [
            {
                "id": "tech_001",
                "intent": "browser_support",
                "patterns": [
                    "supported browsers",
                    "which browser",
                    "browser compatibility",
                    "browser requirements"
                ],
                "response": "We support the latest versions of Chrome, Firefox, Safari, and Edge. For the best experience, please ensure your browser is up to date.",
                "priority": 7
            },
            {
                "id": "tech_002",
                "intent": "mobile_app",
                "patterns": [
                    "mobile app",
                    "ios app",
                    "android app",
                    "download app"
                ],
                "response": "Our mobile app is available for iOS (App Store) and Android (Google Play). Search for '[Your App Name]' to download.",
                "priority": 8
            },
            {
                "id": "tech_003",
                "intent": "api_access",
                "patterns": [
                    "api documentation",
                    "api access",
                    "developer api",
                    "integrate api"
                ],
                "response": "API documentation is available at docs.yourcompany.com/api. You can generate API keys from your account dashboard under 'Developer Settings'.",
                "priority": 6
            }
        ],
        "general": [
            {
                "id": "gen_001",
                "intent": "greeting",
                "patterns": [
                    "hello",
                    "hi",
                    "hey",
                    "good morning",
                    "good afternoon"
                ],
                "response": "Hello! I'm here to help you with any questions. What can I assist you with today?",
                "priority": 5
            },
            {
                "id": "gen_002",
                "intent": "thanks",
                "patterns": [
                    "thank you",
                    "thanks",
                    "appreciate it",
                    "helpful"
                ],
                "response": "You're welcome! Is there anything else I can help you with?",
                "priority": 5
            },
            {
                "id": "gen_003",
                "intent": "contact_support",
                "patterns": [
                    "talk to human",
                    "speak to agent",
                    "contact support",
                    "human support"
                ],
                "response": "I'll connect you with a human agent. Please hold while I transfer you. Your conversation history will be shared with them.",
                "priority": 15
            }
        ]
    }
    
    kb.load_from_dict(default_rules)
    return kb
