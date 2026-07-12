"""
schemas/code.py
---------------
Pydantic μοντέλα για validation εισόδων και καθαρά response schemas
(Απαίτηση 1 της εργασίας).
"""

from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field, field_validator


# ---------------------------------------------------------------- Requests
class ExperienceLevel(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"


class CodeRequest(BaseModel):
    """Κοινή είσοδος για όλα τα endpoints."""

    code: str = Field(..., description="Ο πηγαίος κώδικας προς ανάλυση")
    language: str = Field(default="python", description="Γλώσσα προγραμματισμού")
    level: ExperienceLevel = Field(
        default=ExperienceLevel.beginner,
        description="Επίπεδο εμπειρίας του χρήστη — προσαρμόζει το ύφος της εξήγησης",
    )

    @field_validator("code")
    @classmethod
    def code_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Ο κώδικας δεν μπορεί να είναι κενός.")
        return v


# ---------------------------------------------------------------- Responses
class ExplainResponse(BaseModel):
    summary: str = Field(description="Σύντομη περίληψη του τι κάνει ο κώδικας")
    explanation: str = Field(description="Αναλυτική εξήγηση βήμα-βήμα (Markdown)")


class Severity(str, Enum):
    info = "info"
    warning = "warning"
    error = "error"


class ReviewFinding(BaseModel):
    """Ένα εύρημα του code review — structured output από το LLM."""

    severity: Severity
    line: Optional[int] = Field(default=None, description="Γραμμή κώδικα (αν εντοπίζεται)")
    title: str = Field(description="Σύντομος τίτλος του ευρήματος")
    description: str = Field(description="Τι είναι το πρόβλημα και γιατί έχει σημασία")
    suggestion: str = Field(description="Προτεινόμενη διόρθωση/βελτίωση")


class ReviewResponse(BaseModel):
    overall_quality: int = Field(ge=1, le=10, description="Συνολική βαθμολογία 1-10")
    summary: str = Field(description="Γενικό σχόλιο για την ποιότητα του κώδικα")
    findings: List[ReviewFinding] = Field(default_factory=list)


class DocumentResponse(BaseModel):
    documented_code: str = Field(description="Ο κώδικας με docstrings και σχόλια")
    notes: str = Field(description="Σημειώσεις για τις αλλαγές που έγιναν")


class TestsResponse(BaseModel):
    test_code: str = Field(description="Παραγόμενα unit tests")
    notes: str = Field(description="Οδηγίες εκτέλεσης / παρατηρήσεις")
