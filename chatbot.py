import streamlit as st
import time
from datetime import datetime


# Page setup
st.set_page_config(page_title="Interactive Chatbot 🤖", page_icon="🤖", layout="centered")

st.title("🤖 Interactive AI Chatbot")
st.markdown("Talk, type, and learn interactively! 🎤💬")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state["messages"] = []
 

# --- Bot logic ---
def get_bot_response(user_input):
    text = user_input.lower().strip()

    if "hi" in text or "hello" in text:
        return "Hello there! 👋 How are you doing today?"
    elif "how are you" in text:
        return "I'm just a bot, but I’m feeling chatty! 😊 How about you?"
    elif "i need your help" in text:
        return "Sure! I'm here to help. What do you need assistance with?"
    elif "statistics" in text:
        return "📊 Statistics helps us analyze and interpret data for insights and predictions."
    elif "ai" in text:
        return "🤖 AI stands for Artificial Intelligence — it helps machines mimic human behavior!"
    elif "machine learning" in text:
        return "🧠 Machine Learning allows computers to learn automatically from data without explicit programming."
    elif "data science" in text:
        return "📈 Data Science combines statistics, coding, and domain knowledge to uncover insights."
    elif "array" in text:
        return "📚 An array is a structure that stores elements at contiguous memory locations."
    elif "python" in text:
        return "🐍 Python is a versatile, beginner-friendly language used in AI, ML, and data science!"
    elif "weather" in text:
        return "☀️ I can’t check live weather yet, but I hope it’s sunny where you are!"
    elif "joke" in text:
        return "😂 Why do Java developers wear glasses? Because they don’t C#!"
    elif "thank" in text:
        return "You’re very welcome! 🙌"
    elif "bye" in text or "goodbye" in text:
        return "Goodbye! 👋 Have a great day!"
    else:
        return f"Hmm 🤔 I didn’t quite catch *'{user_input}'*. Can you rephrase that?"

# --- Voice input using microphone ---
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎙 Listening... Speak now!")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, I didn’t understand what you said."
    except sr.RequestError:
        return "Speech recognition service is unavailable right now."

# --- Typing animation for bot reply ---
def display_bot_typing(message):
    placeholder = st.empty()
    typed = ""
    for ch in message:
        typed += ch
        placeholder.markdown(f"🤖 **Bot:** {typed}")
        time.sleep(0.02)

# --- Text-to-speech (bot voice) ---
def speak_text(text):
    
    engine.runAndWait()

# --- Input section ---
col1, col2 = st.columns([3, 1])
with col1:
    user_input = st.text_input("💬 Type your message:")
with col2:
    voice_button = st.button("🎤 Speak")

if voice_button:
    user_input = recognize_speech()
    st.success(f"You said: {user_input}")

# --- Process input ---
if user_input:
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state["messages"].append(("👤 You", user_input, timestamp))

    bot_reply = get_bot_response(user_input)
    st.session_state["messages"].append(("🤖 Bot", bot_reply, timestamp))
    
    
# --- Display chat history ---
# --- Display chat history with dark colors ---
st.write("### 💭 Chat History")
for sender, msg, time_sent in st.session_state["messages"]:
    if "You" in sender:
        st.markdown(
            f"<div style='background-color:#2E2E2E;color:white;padding:10px;border-radius:10px;margin:4px;'>🕒 {time_sent} — <b>{sender}</b>: {msg}</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"<div style='background-color:#1E1E3F;color:white;padding:10px;border-radius:10px;margin:4px;'>🕒 {time_sent} — <b>{sender}</b>: {msg}</div>",
            unsafe_allow_html=True,
        )


# --- Quick replies ---
st.write("### 🔘 Quick Replies")
col1, col2, col3, col4 = st.columns(4)
if col1.button("😄 Tell me a joke"):
    st.session_state["messages"].append(("👤 You", "Tell me a joke", datetime.now().strftime("%H:%M:%S")))
    st.session_state["messages"].append(("🤖 Bot", get_bot_response("joke"), datetime.now().strftime("%H:%M:%S")))
    speak_text(get_bot_response("joke"))
    st.rerun()

if col2.button("🤖 What is AI?"):
    st.session_state["messages"].append(("👤 You", "What is AI?", datetime.now().strftime("%H:%M:%S")))
    st.session_state["messages"].append(("🤖 Bot", get_bot_response("ai"), datetime.now().strftime("%H:%M:%S")))
    speak_text(get_bot_response("ai"))
    st.rerun()

if col3.button("📊 Statistics"):
    st.session_state["messages"].append(("👤 You", "What is Statistics?", datetime.now().strftime("%H:%M:%S")))
    st.session_state["messages"].append(("🤖 Bot", get_bot_response("statistics"), datetime.now().strftime("%H:%M:%S")))
    speak_text(get_bot_response("statistics"))
    st.rerun()

if col4.button("👋 Bye"):
    st.session_state["messages"].append(("👤 You", "Bye", datetime.now().strftime("%H:%M:%S")))
    st.session_state["messages"].append(("🤖 Bot", get_bot_response("bye"), datetime.now().strftime("%H:%M:%S")))
    speak_text(get_bot_response("bye"))
    st.rerun()
