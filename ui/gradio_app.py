"""
ui/gradio_app.py
----------------
Το User Interface της εφαρμογής (Απαίτηση 3), υλοποιημένο με Gradio.

ΣΗΜΑΝΤΙΚΟ: Το UI ΔΕΝ καλεί το LLM απευθείας. Στέλνει HTTP requests στο
FastAPI backend, ακολουθώντας τη ροή: UI -> FastAPI -> GenAI Layer.

Εκτέλεση (με το backend ήδη να τρέχει):
    python ui/gradio_app.py
"""

import requests
import gradio as gr

API_URL = "http://127.0.0.1:8000/api"

LANGUAGES = ["python", "javascript", "java", "c", "c++", "c#", "go", "sql", "html/css"]
LEVELS = {"Αρχάριος": "beginner", "Μεσαίο": "intermediate", "Προχωρημένος": "advanced"}

SEVERITY_BADGE = {"error": "🔴 Σφάλμα", "warning": "🟠 Προειδοποίηση", "info": "🔵 Πληροφορία"}


def _post(endpoint: str, code: str, language: str, level_label: str) -> dict:
    """Βοηθητική συνάρτηση: κλήση στο backend με βασικό error handling."""
    if not code.strip():
        raise gr.Error("Επικόλλησε πρώτα κάποιον κώδικα.")
    try:
        resp = requests.post(
            f"{API_URL}/{endpoint}",
            json={"code": code, "language": language, "level": LEVELS[level_label]},
            timeout=120,
        )
    except requests.ConnectionError as exc:
        raise gr.Error(
            "Δεν βρέθηκε το backend. Τρέχει το uvicorn στη θύρα 8000;"
        ) from exc
    if resp.status_code != 200:
        detail = resp.json().get("detail", resp.text)
        raise gr.Error(f"Σφάλμα από το API ({resp.status_code}): {detail}")
    return resp.json()


# ------------------------------------------------------------ Λειτουργίες
def explain(code, language, level):
    data = _post("explain", code, language, level)
    return f"### Περίληψη\n{data['summary']}\n\n### Αναλυτική εξήγηση\n{data['explanation']}"


def review(code, language, level):
    data = _post("review", code, language, level)
    md = [f"### Βαθμολογία: {data['overall_quality']}/10", data["summary"], ""]
    if not data["findings"]:
        md.append("✅ Δεν εντοπίστηκαν προβλήματα.")
    for f in data["findings"]:
        line = f" (γραμμή {f['line']})" if f.get("line") else ""
        md.append(f"---\n**{SEVERITY_BADGE.get(f['severity'], f['severity'])} — {f['title']}**{line}")
        md.append(f"{f['description']}")
        md.append(f"💡 *Πρόταση:* {f['suggestion']}")
    return "\n\n".join(md)


def document(code, language, level):
    data = _post("document", code, language, level)
    return data["documented_code"], data["notes"]


def tests(code, language, level):
    data = _post("tests", code, language, level)
    return data["test_code"], data["notes"]


def load_file(file):
    """Φόρτωση κώδικα από αρχείο που ανεβάζει ο χρήστης."""
    if file is None:
        return ""
    with open(file.name, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


# ------------------------------------------------------------ Διεπαφή
with gr.Blocks(title="CodeMentor — AI Code Assistant") as demo:
    gr.Markdown(
        "# 🧑‍💻 CodeMentor\n"
        "AI βοηθός που **εξηγεί**, **ελέγχει**, **τεκμηριώνει** κώδικα "
        "και **γράφει unit tests**."
    )

    with gr.Row():
        with gr.Column(scale=2):
            code_in = gr.Code(label="Ο κώδικάς σου", language="python", lines=18)
            file_in = gr.File(label="...ή ανέβασε αρχείο", file_count="single")
            file_in.change(load_file, inputs=file_in, outputs=code_in)
        with gr.Column(scale=1):
            lang_in = gr.Dropdown(LANGUAGES, value="python", label="Γλώσσα")
            level_in = gr.Radio(list(LEVELS), value="Αρχάριος", label="Το επίπεδό σου")

    with gr.Tab("📖 Εξήγηση"):
        explain_btn = gr.Button("Εξήγησέ μου τον κώδικα", variant="primary")
        explain_out = gr.Markdown()
        explain_btn.click(explain, [code_in, lang_in, level_in], explain_out)

    with gr.Tab("🔍 Code Review"):
        review_btn = gr.Button("Κάνε review", variant="primary")
        review_out = gr.Markdown()
        review_btn.click(review, [code_in, lang_in, level_in], review_out)

    with gr.Tab("📝 Τεκμηρίωση"):
        doc_btn = gr.Button("Πρόσθεσε docstrings & σχόλια", variant="primary")
        doc_code_out = gr.Code(label="Τεκμηριωμένος κώδικας")
        doc_notes_out = gr.Markdown()
        doc_btn.click(document, [code_in, lang_in, level_in], [doc_code_out, doc_notes_out])

    with gr.Tab("🧪 Unit Tests"):
        tests_btn = gr.Button("Δημιούργησε tests", variant="primary")
        tests_code_out = gr.Code(label="Test κώδικας")
        tests_notes_out = gr.Markdown()
        tests_btn.click(tests, [code_in, lang_in, level_in], [tests_code_out, tests_notes_out])


if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
