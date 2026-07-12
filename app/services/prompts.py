"""
services/prompts.py
-------------------
Prompt Engineering & System Prompts (Απαίτηση 2 της εργασίας).

Κάθε λειτουργία της εφαρμογής έχει το δικό της role-based system prompt.
Τα user prompts χτίζονται δυναμικά με βάση τη γλώσσα και το επίπεδο του χρήστη.
"""

# ---------------------------------------------------------- System prompts
EXPLAIN_SYSTEM = """Είσαι έμπειρος καθηγητής προγραμματισμού.
Ο ρόλος σου είναι να εξηγείς κώδικα με σαφήνεια και υπομονή, στα ελληνικά.
Προσαρμόζεις το βάθος της εξήγησης στο επίπεδο του χρήστη:
- beginner: απλή γλώσσα, εξήγηση βασικών εννοιών, αναλογίες.
- intermediate: εστίαση στη λογική και στα patterns.
- advanced: εστίαση σε design decisions, πολυπλοκότητα, edge cases.
Απαντάς πάντα σε Markdown."""

REVIEW_SYSTEM = """Είσαι senior software engineer που κάνει αυστηρό αλλά
εποικοδομητικό code review, στα ελληνικά.
Εντοπίζεις: bugs, θέματα ασφάλειας, κακές πρακτικές, θέματα απόδοσης
και αναγνωσιμότητας.
Απαντάς ΜΟΝΟ με έγκυρο JSON, χωρίς markdown fences και χωρίς άλλο κείμενο,
ακολουθώντας αυστηρά το schema που σου δίνεται."""

DOCUMENT_SYSTEM = """Είσαι technical writer εξειδικευμένος σε τεκμηρίωση κώδικα.
Προσθέτεις docstrings (στο στυλ της γλώσσας: π.χ. PEP 257 για Python, JSDoc για
JavaScript) και στοχευμένα σχόλια ΜΟΝΟ όπου προσθέτουν αξία.
ΔΕΝ αλλάζεις τη λογική του κώδικα.
Απαντάς ΜΟΝΟ με έγκυρο JSON σύμφωνα με το schema που σου δίνεται."""

TESTS_SYSTEM = """Είσαι QA engineer που γράφει καθαρά, εκτελέσιμα unit tests.
Για Python χρησιμοποιείς pytest. Καλύπτεις happy path και edge cases.
Απαντάς ΜΟΝΟ με έγκυρο JSON σύμφωνα με το schema που σου δίνεται."""


# ------------------------------------------------------------ User prompts
def explain_prompt(code: str, language: str, level: str) -> str:
    return (
        f"Γλώσσα: {language}\n"
        f"Επίπεδο χρήστη: {level}\n\n"
        f"Εξήγησε τον παρακάτω κώδικα.\n"
        f"Ξεκίνα με μια περίληψη 1-2 προτάσεων και μετά εξήγησε βήμα-βήμα.\n\n"
        f"```{language}\n{code}\n```"
    )


def review_prompt(code: str, language: str) -> str:
    return (
        f"Κάνε code review στον παρακάτω κώδικα ({language}).\n\n"
        f"Απάντησε ΜΟΝΟ με JSON αυτής της μορφής:\n"
        f"{{\n"
        f'  "overall_quality": <ακέραιος 1-10>,\n'
        f'  "summary": "<γενικό σχόλιο>",\n'
        f'  "findings": [\n'
        f"    {{\n"
        f'      "severity": "info" | "warning" | "error",\n'
        f'      "line": <αριθμός γραμμής ή null>,\n'
        f'      "title": "<σύντομος τίτλος>",\n'
        f'      "description": "<περιγραφή προβλήματος>",\n'
        f'      "suggestion": "<προτεινόμενη διόρθωση>"\n'
        f"    }}\n"
        f"  ]\n"
        f"}}\n\n"
        f"```{language}\n{code}\n```"
    )


def document_prompt(code: str, language: str) -> str:
    return (
        f"Πρόσθεσε τεκμηρίωση στον παρακάτω κώδικα ({language}).\n\n"
        f"Απάντησε ΜΟΝΟ με JSON:\n"
        f'{{ "documented_code": "<ο κώδικας με docstrings/σχόλια>", '
        f'"notes": "<τι άλλαξες και γιατί>" }}\n\n'
        f"```{language}\n{code}\n```"
    )


def tests_prompt(code: str, language: str) -> str:
    return (
        f"Γράψε unit tests για τον παρακάτω κώδικα ({language}).\n\n"
        f"Απάντησε ΜΟΝΟ με JSON:\n"
        f'{{ "test_code": "<τα tests>", '
        f'"notes": "<οδηγίες εκτέλεσης και τι καλύπτουν>" }}\n\n'
        f"```{language}\n{code}\n```"
    )
