"""
main.py
-------
Σημείο εκκίνησης του FastAPI backend.

Εκτέλεση:
    uvicorn app.main:app --reload

Αυτόματη τεκμηρίωση (Swagger/OpenAPI): http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import code

app = FastAPI(
    title=f"{settings.app_name} API",
    description=(
        "AI Code Assistant: εξηγεί, ελέγχει, τεκμηριώνει κώδικα "
        "και παράγει unit tests με χρήση Generative AI."
    ),
    version="1.0.0",
)

# CORS: επιτρέπει στο Gradio UI (διαφορετική πόρτα) να καλεί το API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(code.router)


@app.get("/health", tags=["system"], summary="Έλεγχος λειτουργίας")
def health() -> dict:
    """Απλό health check για να επιβεβαιώνεται ότι το backend τρέχει."""
    return {"status": "ok", "app": settings.app_name, "model": settings.llm_model}
