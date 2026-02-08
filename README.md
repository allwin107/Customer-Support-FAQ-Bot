# Customer Support FAQ Bot - Rule-Based Expert System

A rule-based chatbot that provides automated customer support using expert system principles.

## Features

- Pattern matching with keyword and regex support
- Decision tree logic for multi-turn conversations
- Context tracking across conversation sessions
- Intent classification with confidence scoring
- Fallback mechanisms and human escalation
- Admin portal for rule management
- Analytics and reporting

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Access the chat interface at `http://localhost:5000`
4. Access the admin portal at `http://localhost:5000/admin`

## Project Structure

- `app.py` - Main Flask application
- `rule_engine.py` - Core rule matching and decision logic
- `knowledge_base.py` - FAQ storage and management
- `context_manager.py` - Session and context tracking
- `static/` - Frontend assets (CSS, JS)
- `templates/` - HTML templates
- `data/` - Knowledge base data files

## Configuration

Edit `config.py` to customize:
- Confidence thresholds
- Session timeout
- Integration settings
