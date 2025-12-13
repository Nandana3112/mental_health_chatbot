# Mental Health Chatbot

## Overview
**Mental Health Chatbot** is a Python-based conversational assistant designed to support users with mental health-related queries and concerns. This project leverages Natural Language Processing (NLP) techniques to understand user input and provide empathetic, informative responses. Its primary goal is to offer a safe, supportive environment and point users toward helpful resources.

## Features
- **Conversational Support:** Engage users in natural, supportive dialogue about mental health topics.
- **Resource Suggestions:** Provide links and information to external mental health resources.
- **Crisis Awareness:** Detect keywords or phrases indicating distress and escalate or suggest professional help if needed.
- **Privacy Respect:** Does not store personal user data; designed with confidentiality in mind.

## Tech Stack
- **Programming Language:** Python
- **Libraries:** fastapi, transformers, Streamlit (for web interface)

## Getting Started

### Prerequisites
- Python 3.7+
- LM Studio running on http://localhost:1234 (for LLM functionality)
- Recommended: Create and activate a virtual environment

### Installation
Clone the repository:
```bash
git clone https://github.com/Nandana3112/mental_health_chatbot.git
cd mental_health_chatbot
```

#### Option 1: Automated Setup (Recommended)
Run the setup script:
```bash
bash setup.sh
```

#### Option 2: Manual Setup
Install dependencies:
```bash
pip install -r app/req.txt
```

### Usage
1. **Start LM Studio**: Ensure LM Studio is running on http://localhost:1234
2. **Run the backend**:
```bash
uvicorn app.main:app --reload
```
3. **Run the frontend** (in another terminal):
```bash
streamlit run frontend/app.py
```
4. Open your browser to the Streamlit URL (usually http://localhost:8501)

## Example Conversation
```
User: I'm feeling anxious lately.
Chatbot: I'm sorry you're feeling this way. Would you like to talk more about it or get some tips for managing anxiety?
```

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request. For significant changes, open an issue to discuss your ideas.

## License
This project currently has no license specified. Please add a LICENSE file to clarify usage rights.

## Disclaimer
This chatbot is not a substitute for professional medical advice, diagnosis, or treatment. In case of emergency, contact a mental health professional or emergency services.

---

**Project by [Nandana3112](https://github.com/Nandana3112)**
