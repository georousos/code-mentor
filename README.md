# CodeMentor — AI Code Assistant

Εφαρμογή Generative AI που εξηγεί, κάνει code review, τεκμηριώνει κώδικα και παράγει unit tests.

Αρχιτεκτονική: Gradio UI -> FastAPI backend -> GenAI Layer.

Τελική εργασία — AI for Developers (ΟΠΑ, ΚΕΔΙΒΙΜ).

## 1. Installation

    git clone https://github.com/georousos/code-mentor.git
    cd code-mentor
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env

Άνοιξε το .env και συμπλήρωσε το LLM_API_KEY σου.

## 2. Run backend

    uvicorn app.main:app --reload

Swagger docs: http://127.0.0.1:8000/docs

## 3. Run UI

Σε δεύτερο terminal, με ενεργό το venv:

    python ui/gradio_app.py

Άνοιξε το http://127.0.0.1:7860

## 4. API endpoints

- GET /health — έλεγχος λειτουργίας
- POST /api/explain — εξήγηση κώδικα ανά επίπεδο χρήστη
- POST /api/review — code review με structured JSON ευρήματα
- POST /api/document — προσθήκη docstrings και σχολίων
- POST /api/tests — δημιουργία unit tests

## 5. GenAI logic

- Role-based system prompts: διαφορετικός ρόλος ανά λειτουργία (app/services/prompts.py)
- Prompt engineering: δυναμικά prompts με γλώσσα και επίπεδο χρήστη, temperature 0.2
- Structured outputs: αυστηρό JSON με επικύρωση Pydantic (app/schemas/code.py)

## 6. Documentation

Πλήρες documentation: docs/CodeMentor_Documentation.docx

Παραδείγματα χρήσης: φάκελος examples/
