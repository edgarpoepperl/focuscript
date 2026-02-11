"""
Pydantic-Modelle für den AI-Tutor MVP.
Definiert Request- und Response-Strukturen für den /tutor/respond Endpoint.
"""

from pydantic import BaseModel, Field


class TutorRequest(BaseModel):
    """
    Request-Modell für Tutor-Anfragen.
    Enthält Kontext über Lernpfad, Modul und Benutzereingabe.
    """
    user_id: str = Field(..., example="user_123")
    learning_path: str = Field(..., example="Python Grundlagen")
    module_id: str = Field(..., example="modul_01_variablen")
    user_role: str = Field(..., example="student")
    module_status: str = Field(..., example="in_progress")
    user_input: str = Field(..., example="Was ist eine Variable?")


class TutorResponse(BaseModel):
    """
    Response-Modell für Tutor-Antworten.
    Enthält die Antwort des Tutors und Modul-Status.
    """
    tutor_response: str = Field(..., example="Das ist eine Tutor-Antwort...")
    module_complete: bool = Field(..., example=False)
