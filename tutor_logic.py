
import os
import json
import requests
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai


# 1. CONFIGURATION

load_dotenv(Path(__file__).with_name(".env.txt"))

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen3:1.7b"


# 2. AI RESPONSE PROCESSING

def parse_response(text):
    text = text.strip()

    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]

    return json.loads(text)


# 3. GEMINI AI (ONLINE)

def ask_gemini(prompt):

    if client is None:
        raise RuntimeError(
            "Gemini API key not found. Check your .env.txt file."
        )

    print("FAHHEMNI: Using Gemini Online...")

    start_time = time.perf_counter()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    print(
        "Gemini request time:",
        round(time.perf_counter() - start_time, 2),
        "seconds"
    )

    return parse_response(response.text)


# 4. OLLAMA AI (PRIVATE / OFFLINE)

def ask_ollama(prompt):

    print("FAHHEMNI: Using Ollama Offline...")

    start_time = time.perf_counter()

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=(10, 600)
    )

    print("Ollama request time:", round(time.perf_counter() - start_time, 2), "seconds")

    response.raise_for_status()

    data = response.json()

    return parse_response(data["response"])


# 5. MAIN INVESTIGATION

def investigate(exercise, attempt, mode="private"):

    prompt = f"""
You are FAHHEMNI, an intelligent and patient AI tutor.

Your mission is to understand students' reasoning
and help them discover their mistakes.

EXERCISE:
{exercise}

STUDENT'S ATTEMPT:
{attempt}

Analyze the student's answer.

Identify:
1. The concept being tested.
2. The likely misconception or mistake.
3. A simple hint without immediately giving the answer.
4. A learning bridge to review missing knowledge.
5. A similar exercise to test understanding.
6. A Tunisian Arabic (Tunisian Derja) explanation.

Examples of correct Tunisian Derja:
"El mochkel ennou ma dharbtich 3 fil 2."
"Ki 3andek 3 brackets, lezem tedhreb 3 fi kol terme."
"Fahhem rou7ek: 3(x+2) ya3ni 3*x + 3*2."

Keep the explanation short, friendly and natural.

If the student's answer is correct, acknowledge it
and propose a more challenging question.

Return ONLY valid JSON using exactly these keys:

{{
    "status": "investigating",
    "concept": "Concept name",
    "diagnosis": "Explanation of the student's mistake",
    "hint": "A helpful hint",
    "bridge": "What the student should review",
    "derja": "Explanation in Tunisian Derja",
    "next_question": "A similar exercise",
    "message": "An encouraging message"
}}

Use clear, simple language.
Do not invent information about the student's reasoning.
If the reasoning is unclear, ask a question.
"""

    # Respect the student's selected AI mode.
    if mode == "private":
        return ask_ollama(prompt)

    elif mode == "online":
        return ask_gemini(prompt)

    else:
        raise ValueError("Invalid AI mode selected.")
