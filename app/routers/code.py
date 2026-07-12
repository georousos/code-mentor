"""
routers/code.py
---------------
Τα API endpoints της εφαρμογής (Απαίτηση 1).
Κάθε endpoint: validation εισόδου -> κλήση GenAI layer -> καθαρό response schema.
"""

from fastapi import APIRouter, HTTPException

from app.config import settings
from app.schemas.code import (
    CodeRequest,
    DocumentResponse,
    ExplainResponse,
    ReviewResponse,
    TestsResponse,
)
from app.services import llm_service
from app.services.llm_service import LLMError

router = APIRouter(prefix="/api", tags=["code-assistant"])


def _check_size(code: str) -> None:
    """Βασικό error handling: όριο μεγέθους εισόδου."""
    if len(code) > settings.max_code_chars:
        raise HTTPException(
            status_code=413,
            detail=f"Ο κώδικας ξεπερνά το όριο των {settings.max_code_chars} χαρακτήρων.",
        )


@router.post("/explain", response_model=ExplainResponse, summary="Εξήγηση κώδικα")
def explain(request: CodeRequest) -> ExplainResponse:
    """Εξηγεί τι κάνει ο κώδικας, προσαρμοσμένα στο επίπεδο του χρήστη."""
    _check_size(request.code)
    try:
        return llm_service.explain_code(request.code, request.language, request.level.value)
    except LLMError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.post("/review", response_model=ReviewResponse, summary="Code review")
def review(request: CodeRequest) -> ReviewResponse:
    """Κάνει code review και επιστρέφει structured ευρήματα (JSON schema)."""
    _check_size(request.code)
    try:
        return llm_service.review_code(request.code, request.language)
    except LLMError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.post("/document", response_model=DocumentResponse, summary="Τεκμηρίωση κώδικα")
def document(request: CodeRequest) -> DocumentResponse:
    """Προσθέτει docstrings και σχόλια χωρίς να αλλάζει τη λογική."""
    _check_size(request.code)
    try:
        return llm_service.document_code(request.code, request.language)
    except LLMError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.post("/tests", response_model=TestsResponse, summary="Δημιουργία unit tests")
def tests(request: CodeRequest) -> TestsResponse:
    """Παράγει unit tests για τον κώδικα."""
    _check_size(request.code)
    try:
        return llm_service.generate_tests(request.code, request.language)
    except LLMError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
