# app/assembler.py
# Zusammenbau-Logik für focuscript-Kapitel

import json
from app.ai import call_openai
from app.prompts import ASSEMBLER_PROMPTS


def assemble_modul_03(user: dict, answers: dict) -> dict:
    """
    Baut das Kapitel 'Reduktion' für ein focuscript.

    Erwartet:
    user = {"name": "..."}
    answers = {
        "modul_01": "...",
        "modul_03": [ "...", "..." ]
    }
    """

    chapter = {
        "title": "Reduktion",
        "sections": []
    }

    # -------------------------
    # Wissensartikel laden
    # -------------------------
    with open(
        "knowledge_pool/focuscript_01_website_klarheit/modul_03_reduktion.json",
        "r",
        encoding="utf-8"
    ) as f:
        knowledge_article = json.load(f)

    # -------------------------
    # 1) Personalisierte Einordnung
    # -------------------------
    intro_prompt = ASSEMBLER_PROMPTS["modul_03_intro"].format(
        name=user["name"],
        ziel=answers["modul_01"],
        blockaden=", ".join(answers["modul_03"])
    )

    intro_text = call_openai(intro_prompt)

    chapter["sections"].append({
        "type": "intro_personal",
        "content": intro_text
    })

    # -------------------------
    # 2) Wissensartikel (1:1)
    # -------------------------
    chapter["sections"].append({
        "type": "knowledge",
        "content": knowledge_article["text"]
    })

    # -------------------------
    # 3) Individuelle Reflexion
    # -------------------------
    reflection_prompt = ASSEMBLER_PROMPTS["modul_03_reflection"].format(
        name=user["name"],
        blockaden=", ".join(answers["modul_03"])
    )

    reflection_text = call_openai(reflection_prompt)

    chapter["sections"].append({
        "type": "reflection_personal",
        "content": reflection_text
    })

    return chapter
