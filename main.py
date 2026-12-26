"""Ponto de entrada usado pelo serviço do Render (uvicorn main:app na raiz do repositório).

O código da API fica em ocr_app/backend; este arquivo só o expõe a partir da raiz.
"""
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent / "ocr_app" / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from server import app  # noqa: E402

__all__ = ["app"]
