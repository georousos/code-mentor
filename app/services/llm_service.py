"""
services/llm_service.py
-----------------------
Το GenAI Layer της εφαρμογής (βλ. αρχιτεκτονική).

Εδώ γίνεται:
- η επικοινωνία με το LLM (OpenAI-συμβατό API),
- η εκτέλεση των prompts,
- το parsing των structured (JSON) απαντήσεων σε Pydantic μοντέλα.
"""

import json
import logging

from openai import OpenAI

from app.config import settings
from app.schemas.code import (
    DocumentResponse,
    ExplainResponse,
    ReviewResponse,
    TestsResponse,
)
from app.services import prompts

logger = logging.getLogger(__name__)

class LLMError(Exception):
    """Σφάλμα κατά την κλήση ή το parsing της απάντησης του LLM."""


_client: OpenAI | None = None


def _get_client() -> OpenAI:
    """Lazy initialization: ο client δημιουργείται στην πρώτη κλήση,
    ώστε η εφαρμογή να ξεκινά ακόμα κι αν λείπει προσωρινά το .env,
    και να δίνουμε κατανοητό μήνυμα σφάλματος."""
    global _client
    if _client is None:
        if not settings.llm_api_key:
            raise LLMError(
                "Δεν έχει οριστεί LLM_API_KEY. Αντέγραψε το .env.example σε .env "
                "και συμπλήρωσε το κλειδί σου."
            )
        _client = OpenAI(api_key=settings.llm_api_key, base_url=settings.llm_base_url)
    return _client


def _chat(system: str, user: str, json_mode: bool = False) -> str:
    """Χαμηλού επιπέδου κλήση στο LLM. Επιστρέφει το κείμενο της απάντησης."""
    try:
        kwargs = {}
        if json_mode:
            # Ζητάμε από το API να εγγυηθεί έγκυρο JSON (structured output).
            kwargs["response_format"] = {"type": "json_object"}
        response = _get_client().chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            temperature=0.2,
            **kwargs,
        )
        return response.choices[0].message.content or ""
    except Exception as exc:  # noqa: BLE001
        logger.exception("LLM call failed")
        raise LLMError(f"Αποτυχία κλήσης στο LLM: {exc}") from exc


def _parse_json(text: str) -> dict:
    """Καθαρίζει τυχόν markdown fences και κάνει parse το JSON."""
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise LLMError("Το LLM δεν επέστρεψε έγκυρο JSON.") from exc


def _validate(model_cls, data: dict):
    """Επικύρωση του JSON απέναντι στο Pydantic schema, με καθαρό σφάλμα."""
    try:
        return model_cls(**data)
    except Exception as exc:  # pydantic.ValidationError κ.ά.
        raise LLMError(
            f"Η απάντηση του LLM δεν ταιριάζει στο αναμενόμενο schema: {exc}"
        ) from exc


# ------------------------------------------------------------ Public API
def explain_code(code: str, language: str, level: str) -> ExplainResponse:
    text = _chat(prompts.EXPLAIN_SYSTEM, prompts.explain_prompt(code, language, level))
    # Η πρώτη παράγραφος είναι η περίληψη, το υπόλοιπο η αναλυτική εξήγηση.
    parts = text.split("\n\n", 1)
    summary = parts[0].strip()
    explanation = parts[1].strip() if len(parts) > 1 else text
    return ExplainResponse(summary=summary, explanation=explanation)


def review_code(code: str, language: str) -> ReviewResponse:
    text = _chat(prompts.REVIEW_SYSTEM, prompts.review_prompt(code, language), json_mode=True)
    data = _parse_json(text)
    return _validate(ReviewResponse, data)


def document_code(code: str, language: str) -> DocumentResponse:
    text = _chat(prompts.DOCUMENT_SYSTEM, prompts.document_prompt(code, language), json_mode=True)
    data = _parse_json(text)
    return _validate(DocumentResponse, data)


def generate_tests(code: str, language: str) -> TestsResponse:
    text = _chat(prompts.TESTS_SYSTEM, prompts.tests_prompt(code, language), json_mode=True)
    data = _parse_json(text)
    return _validate(TestsResponse, data)
