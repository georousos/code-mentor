"""
config.py
---------
Κεντρικές ρυθμίσεις της εφαρμογής.
Οι τιμές διαβάζονται από το αρχείο .env (δες .env.example).
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # --- LLM provider ---
    # Δουλεύει με οποιοδήποτε OpenAI-συμβατό API:
    #   OpenAI:    LLM_BASE_URL=https://api.openai.com/v1      LLM_MODEL=gpt-4o-mini
    #   Groq:      LLM_BASE_URL=https://api.groq.com/openai/v1 LLM_MODEL=llama-3.3-70b-versatile
    #   Anthropic: LLM_BASE_URL=https://api.anthropic.com/v1/  LLM_MODEL=claude-sonnet-4-6
    llm_api_key: str = ""
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"

    # --- App ---
    app_name: str = "CodeMentor"
    max_code_chars: int = 20000  # όριο μεγέθους κώδικα στην είσοδο

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
