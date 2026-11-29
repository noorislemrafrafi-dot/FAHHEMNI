
# FAHHEMNI

### An AI-Powered Learning Assistant

FAHHEMNI is an intelligent tutoring web application designed to help students understand their mistakes instead of simply giving them the correct answer.

## Features

- AI-powered analysis of student answers.
- Identification of possible misconceptions.
- Personalized hints and learning recommendations.
- Similar exercises to reinforce understanding.
- Tunisian Derja explanations.
- Private Mode using a locally running Ollama model.
- Online Mode using Google Gemini.

## Technologies

- Python
- Flask
- HTML, CSS and JavaScript
- Ollama (Qwen3 1.7B)
- Google Gemini API

## Requirements

- Python 3.12
- Ollama
- The Qwen3 1.7B model
- Internet connection and a Gemini API key for Online Mode.

## Installation

1. Clone or download this repository.
2. Install the required Python packages:
```bash
cd /d C:\Users\hp\Desktop\FAHHEMNI
```
```bash
dir
```
```bash
py -3.12 -m pip install -r requirements.txt
```

3. For Private Mode, install Ollama and download the model:

```bash
ollama pull qwen3:1.7b
```

4. For Online Mode, create a local `.env.txt` file in the project root containing:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

Never upload this file or your API key to GitHub.

## Run the application

Start Ollama for Private Mode, then run:

```bash
py -3.12 app.py
```

Open your browser at:

http://127.0.0.1:5000

Choose Private Mode or Online Mode in the application.

## Privacy

Private Mode processes prompts using a locally running Ollama model. Online Mode sends the submitted exercise and answer to Google Gemini.

## Future Improvements

- Image and handwriting recognition.
- Voice interaction.
- Student progress tracking.
- Personalized learning paths.

---

**FAHHEMNI — Helping students understand, not just answer.**
