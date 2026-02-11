# AI-Tutor MVP

Minimales FastAPI MVP für einen AI-gesteuerten Tutor.

## Setup & Start

```bash
# 1. Virtual Environment erstellen
python3 -m venv venv

# 2. Virtual Environment aktivieren
source venv/bin/activate

# 3. Dependencies installieren
pip install -r requirements.txt

# 4. Server starten
uvicorn app.main:app --reload
```

Der Server läuft auf: http://localhost:8000

## Testen

### Option 1: Swagger UI (empfohlen für erste Tests)
Öffne im Browser: http://localhost:8000/docs

Dort kannst du die Endpoints interaktiv testen:
1. Klicke auf `/tutor/respond` → "Try it out"
2. Fülle das JSON aus
3. Klicke "Execute"

### Option 2: Health-Check mit curl
```bash
curl http://localhost:8000/health
```

Erwartete Antwort:
```json
{
  "status": "healthy",
  "service": "ai-tutor-mvp"
}
```

### Option 3: Tutor-Endpoint mit curl
```bash
curl -X POST "http://localhost:8000/tutor/respond" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user_123",
    "learning_path": "Python Grundlagen",
    "module_id": "modul_01_variablen",
    "user_role": "student",
    "module_status": "in_progress",
    "user_input": "Was ist eine Variable?"
  }'
```

Erwartete Antwort:
```json
{
  "tutor_response": "Hallo test_user_123! Ich habe deine Eingabe erhalten: 'Was ist eine Variable?'. Du befindest dich im Lernpfad 'Python Grundlagen', Modul 'modul_01_variablen'. Dies ist eine Platzhalter-Antwort.",
  "module_complete": false
}
```

### Option 4: Python-Script für Tests
```python
import requests

# Health-Check
response = requests.get("http://localhost:8000/health")
print("Health:", response.json())

# Tutor-Anfrage
payload = {
    "user_id": "test_user_456",
    "learning_path": "Python Basics",
    "module_id": "mod_01",
    "user_role": "student",
    "module_status": "in_progress",
    "user_input": "Wie funktionieren Listen?"
}
response = requests.post("http://localhost:8000/tutor/respond", json=payload)
print("Tutor Response:", response.json())
```

## API Dokumentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Nächste Schritte

- [ ] OpenAI-Integration hinzufügen
- [ ] Datenbank für Verlauf
- [ ] Authentication
- [ ] Erweiterte Prompt-Engineering-Logik
