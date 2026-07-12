# CodeMentor — AI Code Assistant

## 1. Περιγραφή

Το **CodeMentor** είναι μια εφαρμογή Generative AI που βοηθά προγραμματιστές (ιδιαίτερα αρχάριους) να δουλέψουν με κώδικα. Ο χρήστης επικολλά κώδικα ή ανεβάζει αρχείο και επιλέγει μία από τέσσερις λειτουργίες:

- **Εξήγηση** — εξηγεί τι κάνει ο κώδικας, προσαρμοσμένα στο επίπεδο του χρήστη.
- **Code Review** — εντοπίζει bugs, θέματα ασφάλειας και κακές πρακτικές, με δομημένα ευρήματα (severity, γραμμή, πρόταση διόρθωσης).
- **Τεκμηρίωση** — προσθέτει docstrings και σχόλια χωρίς να αλλάζει τη λογική.
- **Unit Tests** — παράγει εκτελέσιμα tests (pytest για Python).

**Αρχιτεκτονική:** Gradio UI → FastAPI backend → GenAI Layer (prompts, LLM, structured outputs).

## 2. Installation

Απαιτείται Python 3.10+.


git clone <repo-url>
cd code-mentor

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env             # Windows: copy .env.example .env
# Άνοιξε το .env και βάλε LLM_API_KEY 


## 3. Run backend


uvicorn app.main:app --reload


Το API τρέχει στο `http://127.0.0.1:8000`. Έλεγχος: `http://127.0.0.1:8000/health`

## 4. Run UI

Σε **δεύτερο** terminal (με ενεργό το virtualenv):


python ui/gradio_app.py


Το UI ανοίγει στο `http://127.0.0.1:7860`.

## 5. API endpoints

Αυτόματη τεκμηρίωση Swagger/OpenAPI: **http://127.0.0.1:8000/docs**

| Method | Endpoint | Περιγραφή |
|---|---|---|
| GET | `/health` | Έλεγχος λειτουργίας |
| POST | `/api/explain` | Εξήγηση κώδικα (προσαρμογή στο επίπεδο χρήστη) |
| POST | `/api/review` | Code review με structured JSON ευρήματα |
| POST | `/api/document` | Προσθήκη docstrings/σχολίων |
| POST | `/api/tests` | Δημιουργία unit tests |

Κοινό request body:


{
  "code": "def add(a, b): return a + b",
  "language": "python",
  "level": "beginner"
}

## 6. GenAI logic

Η εφαρμογή αξιοποιεί τρεις τεχνικές GenAI (αιτιολόγηση στο πλήρες documentation):

1. **System prompts / role-based instructions** — κάθε λειτουργία έχει διαφορετικό ρόλο (καθηγητής, senior reviewer, technical writer, QA engineer). Βλ. `app/services/prompts.py`.
2. **Prompt engineering** — δυναμικά prompts με βάση γλώσσα και επίπεδο χρήστη· χαμηλό temperature (0.2) για συνέπεια.
3. **Structured outputs (JSON schemas)** — review/document/tests επιστρέφουν αυστηρό JSON (μέσω `response_format: json_object`) που επικυρώνεται με Pydantic πριν φτάσει στο UI. Βλ. `app/schemas/code.py` και `app/services/llm_service.py`.

## 7. Documentation link

Το πλήρες documentation βρίσκεται στο [`docs/CodeMentor_Documentation.docx`](docs/CodeMentor_Documentation.docx).

Παραδείγματα χρήσης (sample inputs/outputs): φάκελος [`examples/`](examples/).
