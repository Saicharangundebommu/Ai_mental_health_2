import streamlit as st
import google.generativeai as genai
from textblob import TextBlob
from datetime import datetime

st.set_page_config(
    page_title="Mental Health Companion",
    page_icon="🧠",
    layout="wide"
)

if 'messages' not in st.session_state:
    st.session_state.messages = []

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.3:
        return "positive", "😊"
    elif polarity < -0.3:
        return "negative", "😔"
    else:
        return "neutral", "😐"

def get_ai_response(user_message, sentiment):
    try:
        api_key = "AIzaSyDyvhPOdiJpMtWPlomrZxPXUmdOBUwbcCU"
        if not api_key:
            return "Please set your GOOGLE_API_KEY environment variable to use the chatbot."

        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash-001')

        context = f"""You are a compassionate mental health companion chatbot for students.
        The user's current sentiment is: {sentiment}.
        Provide empathetic, supportive responses. Include:
        1. Acknowledgment of their feelings
        2. Supportive guidance
        3. A relaxation tip or coping strategy

        Keep responses warm, concise, and encouraging. Never provide medical diagnosis.
        If the situation seems serious, gently suggest professional help.

        User message: {user_message}"""

        response = model.generate_content(context)
        return response.text
    except Exception as e:
        return f"I'm having trouble connecting right now. Error: {str(e)}"

st.title("🧠 Mental Health Companion Chatbot")
st.markdown("### A safe space for students to talk about stress, anxiety, and well-being")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("---")

    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if "sentiment" in message:
                    st.caption(f"Detected mood: {message['sentiment']} {message['emoji']}")

    user_input = st.chat_input("Share what's on your mind...")

    if user_input:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().strftime("%H:%M")
        })

        sentiment, emoji = analyze_sentiment(user_input)
        st.session_state.messages[-1]["sentiment"] = sentiment
        st.session_state.messages[-1]["emoji"] = emoji

        with st.chat_message("user"):
            st.markdown(user_input)
            st.caption(f"Detected mood: {sentiment} {emoji}")

        with st.spinner("Thinking..."):
            bot_response = get_ai_response(user_input, sentiment)

        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_response,
            "timestamp": datetime.now().strftime("%H:%M")
        })

        with st.chat_message("assistant"):
            st.markdown(bot_response)

        st.rerun()

with col2:

    st.markdown("### 💡 Quick Tips")
    with st.expander("Deep Breathing"):
        st.write("Breathe in for 4 counts, hold for 4, exhale for 4. Repeat 3 times.")

    with st.expander("Grounding Technique"):
        st.write("Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste.")

    with st.expander("When to Seek Help"):
        st.write("If you're experiencing persistent distress, please reach out to a counselor or mental health professional.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

st.markdown("---")
st.caption("This chatbot provides peer support only and is not a substitute for professional mental health care.")
