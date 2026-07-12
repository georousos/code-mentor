# Παραδείγματα χρήσης

- `sample_input_buggy.py` — δείγμα εισόδου με σκόπιμα λάθη (SQL injection, διαίρεση με μηδέν κ.ά.). Επικόλλησέ το στο UI και πάτησε **Code Review**.
- `sample_output_review.json` — ενδεικτική structured απάντηση του endpoint `POST /api/review` για την παραπάνω είσοδο.

## Κλήση μέσω curl


curl -X POST http://127.0.0.1:8000/api/explain \
  -H "Content-Type: application/json" \
  -d '{"code": "def add(a, b):\n    return a + b", "language": "python", "level": "beginner"}'

