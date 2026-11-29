const button = document.getElementById("investigateBtn");

const aiMode = document.getElementById("aiMode");
const modeDescription = document.getElementById("modeDescription");

// Update description when student changes AI mode
aiMode.addEventListener("change", () => {
  if (aiMode.value === "private") {
    modeDescription.textContent =
      "Your exercises stay on your computer. No internet required.";
  } else {
    modeDescription.textContent =
      "Uses Gemini online. Your exercise and attempt are sent to Google.";
  }
});

button.addEventListener("click", async () => {
  const exercise = document.getElementById("exercise").value;
  const attempt = document.getElementById("attempt").value;

  // Get selected AI mode
  const mode = aiMode.value;

  const resultSection = document.getElementById("result");
  const loading = document.getElementById("loading");

  if (!exercise.trim() || !attempt.trim()) {
    alert("Please enter your exercise and your attempt!");
    return;
  }

  button.disabled = true;
  loading.hidden = false;
  resultSection.hidden = true;

  try {
    const response = await fetch("/api/tutor", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        exercise: exercise,
        attempt: attempt,
        mode: mode,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Something went wrong.");
    }

    document.getElementById("diagnosis").textContent = data.diagnosis;
    document.getElementById("hint").textContent = data.hint;
    document.getElementById("bridge").textContent = data.bridge;
    document.getElementById("derja").textContent = data.derja;
    document.getElementById("nextQuestion").textContent = data.next_question;
    document.getElementById("message").textContent = data.message;

    resultSection.hidden = false;
  } catch (error) {
    alert(error.message);
  } finally {
    loading.hidden = true;
    button.disabled = false;
  }
});
