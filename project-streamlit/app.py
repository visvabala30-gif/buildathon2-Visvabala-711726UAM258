"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

# ---------- 1. Page setup ----------
# TODO: your app's name and an emoji
st.set_page_config(page_title="Quizzy tasks", page_icon="🚀")


import streamlit as st

QUESTIONS = [
    {
        "prompt": "Which planet is known as the Red Planet?",
        "choices": ["Venus", "Mars", "Jupiter", "Mercury"],
        "answer": "Mars",
    },
    {
        "prompt": "What is 7 × 8?",
        "choices": ["48", "54", "56", "64"],
        "answer": "56",
    },
    {
        "prompt": "Which ocean is the largest?",
        "choices": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer": "Pacific",
    },
    {
        "prompt":"which continent is the largest?",
        "choices":["INDIA","ASIA","Africa","Australia"],
        "answer":"ASIA",
    }
]

# Remember the quiz progress between reruns.
state = st.session_state
if "quiz_index" not in state:
    state.quiz_index = 0
    state.quiz_score = 0
    state.quiz_submitted = False
    state.quiz_attempt = 0


def check_answer():
    index = state.quiz_index
    choice = state[f"choice_{state.quiz_attempt}_{index}"]
    if choice is None or state.quiz_submitted:
        return

    if choice == QUESTIONS[index]["answer"]:
        state.quiz_score += 1
    state.quiz_submitted = True


def next_question():
    state.quiz_index += 1
    state.quiz_submitted = False


def restart_quiz():
    state.quiz_index = 0
    state.quiz_score = 0
    state.quiz_submitted = False
    state.quiz_attempt += 1


with st.sidebar:
    st.header("Visvabala")
    st.write("A quick multiple-choice quiz. Pick an answer, then check it.")

st.title("🚀 quizzy")
st.caption("Answer four questions and see how many you get right.")

total = len(QUESTIONS)
index = state.quiz_index

if index == total:
    st.subheader("Quizzy tasks")
    st.metric("Final score", f"{state.quiz_score} / {total}")
    st.button("Play again", on_click=restart_quiz)
else:
    st.progress(index / total, text=f"Question {index + 1} of {total}")
    question = QUESTIONS[index]
    st.subheader(question["prompt"])

    choice = st.radio(
        "Choose one answer:",
        question["choices"],
        index=None,
        key=f"choice_{state.quiz_attempt}_{index}",
        disabled=state.quiz_submitted,
    )

    if not state.quiz_submitted:
        st.button("Check answer", on_click=check_answer, disabled=choice is None)
    else:
        if choice == question["answer"]:
            st.success("Correct!")
        else:
            st.error(f"Not quite. The correct answer is {question['answer']}.")

        label = "See results" if index == total - 1 else "Next question"
        st.button(label, on_click=next_question)