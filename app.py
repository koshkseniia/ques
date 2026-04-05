import streamlit as st
import json
from datetime import datetime
import sys
import os

# ---------------- DATA ----------------
version_float = 1.1

questions = [
    {"q": "How easily can you continue studying when background conversations are present?",
     "opts": [("Completely unaffected", 0), ("Slightly distracted but continue working", 1),
              ("Noticeable distraction requiring effort to refocus", 2), ("Frequently lose concentration", 3),
              ("Unable to study effectively", 4)]},
    {"q": "How does music with lyrics influence your ability to focus on academic tasks?",
     "opts": [("Improves my focus significantly", 0), ("Helps slightly", 1), ("No noticeable effect", 2),
              ("Makes focusing harder", 3), ("Prevents concentration entirely", 4)]},
    {"q": "When sudden noises occur (e.g., doors closing, phones ringing), how do you react?",
     "opts": [("Ignore them immediately", 0), ("Brief distraction only", 1), ("Need a short time to regain focus", 2),
              ("Lose track of my work often", 3), ("Cannot return to studying easily", 4)]},
    {"q": "How productive are you in busy public study areas?",
     "opts": [("Highly productive", 0), ("Mostly productive", 1), ("Moderately productive", 2), ("Often distracted", 3),
              ("Very unproductive", 4)]},
    {"q": "How often do you intentionally seek quieter environments to complete tasks?",
     "opts": [("Never needed", 0), ("Rarely needed", 1), ("Sometimes needed", 2), ("Often required", 3),
              ("Always necessary", 4)]},
    {"q": "How well can you maintain attention during long study sessions with environmental noise?",
     "opts": [("Maintain full attention", 0), ("Minor drops in attention", 1), ("Occasional focus loss", 2),
              ("Frequent interruptions in focus", 3), ("Cannot maintain attention", 4)]},
    {"q": "How quickly do you regain focus after being distracted by sound?",
     "opts": [("Immediately", 0), ("Within a few seconds", 1), ("Within a few minutes", 2),
              ("Takes significant effort", 3), ("Very difficult to recover focus", 4)]},
    {"q": "How does studying near electronic device notifications affect your concentration?",
     "opts": [("No impact", 0), ("Slight distraction", 1), ("Moderate interruption", 2), ("Strong distraction", 3),
              ("Stops my studying completely", 4)]},
    {"q": "How often do environmental sounds cause you to reread or repeat material?",
     "opts": [("Never", 0), ("Rarely", 1), ("Sometimes", 2), ("Often", 3), ("Almost always", 4)]},
    {"q": "How effectively can you complete complex problem-solving tasks in a noisy environment?",
     "opts": [("Extremely effectively", 0), ("Mostly effectively", 1), ("Moderately effectively", 2), ("Poorly", 3),
              ("Not effectively at all", 4)]},
    {"q": "How does background noise influence your motivation to continue studying?",
     "opts": [("Increases motivation", 0), ("No change", 1), ("Slightly reduces motivation", 2),
              ("Significantly reduces motivation", 3), ("Makes me stop studying", 4)]},
    {"q": "How frequently do you use headphones or noise-control strategies while studying?",
     "opts": [("Never needed", 0), ("Rarely use them", 1), ("Sometimes use them", 2), ("Often rely on them", 3),
              ("Always required to study", 4)]},
    {"q": "How well can you switch attention back to studying after conversations nearby capture your attention?",
     "opts": [("Immediately refocus", 0), ("Refocus quickly", 1), ("Some delay in refocusing", 2),
              ("Difficult to refocus", 3), ("Unable to refocus easily", 4)]},
    {"q": "How does continuous background noise affect your mental fatigue while studying?",
     "opts": [("Reduces fatigue", 0), ("No noticeable effect", 1), ("Slightly increases fatigue", 2),
              ("Strongly increases fatigue", 3), ("Causes rapid exhaustion", 4)]},
    {"q": "Overall, how tolerant are you to noise while maintaining study performance?",
     "opts": [("Very tolerant", 0), ("Mostly tolerant", 1), ("Moderately tolerant", 2), ("Low tolerance", 3),
              ("Very low tolerance", 4)]}
]

psych_states = {
    "Excellent Noise Adaptability": (0, 8),
    "High Focus Stability.": (8, 17),
    "Moderate Environmental Sensitivity": (18, 26),
    "Reduced Focus Consistency": (27, 35),
    "Noise-Sensitive Study Pattern": (36, 44),
    "High Distractibility": (45, 52),
    "Severe Focus Disruption": (53, 61)
}

# ---------------- HELPERS ----------------
def validate_name(name: str) -> bool:
    return len(name.strip()) > 0 and not any(c.isdigit() for c in name)

def validate_dob(dob: str) -> bool:
    try:
        datetime.strptime(dob, "%Y-%m-%d")
        return True
    except:
        return False

def interpret_score(score: int) -> str:
    for state, (low, high) in psych_states.items():
        if low <= score <= high:
            return state
    return "Unknown"

def save_json(filename: str, data: dict):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

# ---------------- STREAMLIT APP ----------------
st.set_page_config(page_title="Student Psychological Survey")
st.title("📝 Student Psychological Survey")

st.info("Please fill out your details and answer all questions honestly.")

# --- User Info ---
name = st.text_input("Given Name")
surname = st.text_input("Surname")
dob = st.text_input("Date of Birth (YYYY-MM-DD)")
sid = st.text_input("Student ID (digits only)")

# --- Start Survey ---
if st.button("Start Survey"):

    # Validate inputs
    errors = []
    if not validate_name(name):
        errors.append("Invalid given name.")
    if not validate_name(surname):
        errors.append("Invalid surname.")
    if not validate_dob(dob):
        errors.append("Invalid date of birth format. Use YYYY-MM-DD.")
    if not sid.isdigit():
        errors.append("Student ID must be digits only.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        st.success("All inputs are valid. Proceed to answer the questions below.")

        total_score = 0
        answers = []

        for idx, q in enumerate(questions):
            opt_labels = [opt[0] for opt in q["opts"]]
            choice = st.selectbox(f"Q{idx+1}. {q['q']}", opt_labels, key=f"q{idx}")
            score = next(score for label, score in q["opts"] if label == choice)
            total_score += score
            answers.append({
                "question": q["q"],
                "selected_option": choice,
                "score": score
            })

        status = interpret_score(total_score)

        st.markdown(f"## ✅ Your Result: {status}")
        st.markdown(f"**Total Score:** {total_score}")

        # Save results to JSON
        record = {
            "name": name,
            "surname": surname,
            "dob": dob,
            "student_id": sid,
            "total_score": total_score,
            "result": status,
            "answers": answers,
            "version": version_float
        }

        json_filename = f"{sid}_result.json"
        save_json(json_filename, record)

        st.success(f"Your results are saved as {json_filename}")
        st.download_button("Download your result JSON", json.dumps(record, indent=2), file_name=json_filename)
