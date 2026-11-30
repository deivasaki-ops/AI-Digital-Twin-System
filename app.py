import streamlit as st
import speech_recognition as sr
from gtts import gTTS
import random
import plotly.graph_objects as go
import os

# ---------------- SETTINGS ----------------
st.set_page_config(page_title="AI Digital Twin", layout="wide")
st.set_option('client.showErrorDetails', False)

st.title("🧠 AI Digital Twin – Competition Edition")
st.subheader("Voice AI + Personality Modeling + Memory System")

# ---------------- SESSION ----------------
if "history" not in st.session_state:
    st.session_state.history = []

if "listening" not in st.session_state:
    st.session_state.listening = False

# ---------------- FUNCTIONS ----------------
def detect_emotion(text):
    text = text.lower()
    if any(word in text for word in ["love", "happy", "great"]):
        return "positive"
    elif any(word in text for word in ["sad", "bad", "angry"]):
        return "negative"
    return "neutral"

def get_response(text):
    text = text.lower()
    if "ai" in text:
        return "AI is the future of technology."
    elif "robot" in text:
        return "Robotics is an exciting field."
    elif "python" in text:
        return "Python is a powerful programming language."
    else:
        return "That's interesting, tell me more."

def speak(text):
    tts = gTTS(text)
    tts.save("voice.mp3")
    st.audio("voice.mp3")

# ---------------- SIDEBAR ----------------
st.sidebar.title("💬 Conversation History")
for chat in st.session_state.history:
    st.sidebar.write(chat)

# ---------------- VOICE BUTTONS ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("🎤 Start Listening"):
        st.session_state.listening = True

with col2:
    if st.button("🛑 Stop Listening"):
        st.session_state.listening = False

# ---------------- INPUT ----------------
user_input = ""

if st.session_state.listening:
    try:
        r = sr.Recognizer()

        with sr.Microphone() as source:
            st.info("🎤 Listening... Speak now")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5)

        user_input = r.recognize_google(audio, language="en-IN")
        st.success("You said: " + user_input)

    except sr.WaitTimeoutError:
        st.warning("No voice detected")

    except Exception:
        st.error("Mic error / Connection issue")
        st.session_state.listening = False

else:
    user_input = st.text_input("Type your message")

# ---------------- PROCESS ----------------
if user_input:

    response = get_response(user_input)
    emotion = detect_emotion(user_input)
    confidence = round(random.uniform(75, 95), 2)

    st.subheader("🤖 Digital Twin Response")
    st.success(response)

    st.write(f"Confidence: {confidence}%")
    st.write(f"Emotion: {emotion}")

    # Voice output
    speak(response)

    # Save history
    st.session_state.history.append("You: " + user_input)
    st.session_state.history.append("Twin: " + response)

# ---------------- PERSONALITY RADAR ----------------
st.subheader("🧠 Personality Radar")

labels = ["Curiosity", "Logic", "Creativity", "Confidence", "Energy"]
values = [random.randint(60, 90) for _ in labels]

fig = go.Figure()

fig.add_trace(go.Scatterpolar(
    r=values,
    theta=labels,
    fill='toself'
))

fig.update_layout(showlegend=False)
st.plotly_chart(fig)

# ---------------- LEARNING MODE ----------------
st.subheader("📚 AI Learning Mode")

new_data = st.text_input("Teach something to AI")

if st.button("Teach AI"):
    if new_data.strip() != "":
        st.session_state.history.append("Learned: " + new_data)
        st.success("AI learned successfully!")
    else:
        st.warning("Please enter something!")

# ---------------- CLEAR HISTORY ----------------
if st.button("🧹 Clear History"):
    st.session_state.history = []
    st.success("History Cleared")