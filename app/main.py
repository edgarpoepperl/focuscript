"""
FastAPI Main Application
AI Tutor + focuscript System
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
import uuid

# Tutor
from app.models import TutorRequest, TutorResponse
from app.prompts import TUTOR_CORE, get_module_prompt, build_tutor_prompt
from app.ai import call_openai

# focuscript
from app.assembler import assemble_modul_03
from app.pdf_builder import build_focuscript_pdf


# =====================================================
# APP INIT
# =====================================================

app = FastAPI(
    title="AI Tutor & focuscript Engine",
    description="Mentorbasiertes Lern- und PDF-System",
    version="0.2.0",
)

# -----------------------------------------------------
# STATIC FRONTEND (gleiche Origin → kein CORS nötig)
# -----------------------------------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def root():
    return FileResponse("static/index.html")


# =====================================================
# HEALTH CHECK
# =====================================================

@app.get("/health")
def health():
    return {"status": "ok"}


# =====================================================
# MODUL-ABSCHLUSS-HEURISTIK
# =====================================================

def is_module_complete(module_id: str, tutor_answer: str) -> bool:
    return "?" not in tutor_answer


# =====================================================
# TUTOR ENDPOINT
# =====================================================

@app.post("/tutor/respond", response_model=TutorResponse)
def tutor_respond(request: TutorRequest):

    try:
        module_prompt = get_module_prompt(request.module_id)

        context = {
            "learning_path": request.learning_path,
            "module_id": request.module_id,
            "user_role": request.user_role,
            "module_status": request.module_status,
            "user_id": request.user_id,
        }

        final_prompt = build_tutor_prompt(
            tutor_core=TUTOR_CORE,
            module_prompt=module_prompt,
            context=context,
            user_input=request.user_input,
        )

        tutor_answer = call_openai(final_prompt)

        return TutorResponse(
            tutor_response=tutor_answer,
            module_complete=is_module_complete(
                request.module_id,
                tutor_answer
            )
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Tutor-Verarbeitung fehlgeschlagen: {str(e)}"
        )


# =====================================================
# FOCUSCRIPT GENERATE
# =====================================================

@app.post("/focuscript/generate")
def generate_focuscript():
    """
    Baut ein vollständiges focuscript-PDF
    (Test-Version mit Modul 3).
    """

    user = {"name": "Herr Müller"}

    answers = {
        "modul_01": "Die Website soll qualifizierte Anfragen erzeugen.",
        "modul_03": [
            "Zu viele gleichwertige Botschaften",
            "Mehrere gleichwertige Handlungsoptionen"
        ]
    }

    chapter = assemble_modul_03(user, answers)
    chapters = [chapter]

    os.makedirs("generated", exist_ok=True)

    filename = f"focuscript_{uuid.uuid4().hex}.pdf"
    output_path = os.path.join("generated", filename)

    build_focuscript_pdf(user, chapters, output_path)

    return {
        "status": "ok",
        "download_url": f"/focuscript/download/{filename}"
    }


# =====================================================
# FOCUSCRIPT DOWNLOAD
# =====================================================

@app.get("/focuscript/download/{filename}")
def download_focuscript(filename: str):

    file_path = os.path.join("generated", filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="PDF nicht gefunden")

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename=filename
    )
