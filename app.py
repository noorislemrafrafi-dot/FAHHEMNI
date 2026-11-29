
from flask import Flask, render_template, request, jsonify
from tutor_logic import investigate

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/tutor", methods=["POST"])
def tutor():
    data = request.get_json() or {}

    exercise = data.get("exercise", "")
    attempt = data.get("attempt", "")
    mode = data.get("mode", "private")

    if not exercise.strip() or not attempt.strip():
        return jsonify({
            "error": "Please enter both the exercise and your attempt."
        }), 400

    if mode not in ["private", "online"]:
        return jsonify({
            "error": "Invalid AI mode selected."
        }), 400

    try:
        result = investigate(exercise, attempt, mode)
        return jsonify(result)

    except Exception as e:
        print("FAHHEMNI ERROR:", e)

        if mode == "online":
            return jsonify({
                "error": "Gemini is unavailable. Please try again later or manually select Private Mode."
            }), 503

        return jsonify({
            "error": "Offline AI is unavailable. Make sure Ollama is running."
        }), 503


if __name__ == "__main__":
    app.run(debug=True)
