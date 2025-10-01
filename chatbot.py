import streamlit as st

# Title
st.title("🤖 Simple Chatbot")

# Predefined responses
responses = {
    "hello": "Hi there! How can I help you?",
    "how are you": "I'm just a bot, but I'm doing great! 😊",
    "bye": "Goodbye! Have a nice day!",
}

# User input
user_input = st.text_input("You:", "")

if user_input:
    user_input_lower = user_input.lower()
    if user_input_lower in responses:
        st.text_area("Bot:", responses[user_input_lower], height=100)
    else:
        st.text_area("Bot:", "Sorry, I didn't understand that.", height=100)
