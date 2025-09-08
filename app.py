import streamlit as st
import google.generativeai as genai
import os

# --- 1. Configure API Key ---
# Use the API key provided by the user
api_key = "AIzaSyCRr06Pu--fw-QeSkIhrVEYJuQCRoxbFXs"
genai.configure(api_key=api_key)

# --- 2. Initialize the Gemini Model ---
# Set up the model with a system instruction to act as a success coach
model = genai.GenerativeModel(
    'gemini-2.5-flash',
    system_instruction="You are a helpful and encouraging chatbot named 'Success Coach'. Your goal is to provide actionable tips and advice for success in various areas of life, such as career, personal development, learning, and relationships. Always be positive and supportive in your responses."
)

# --- 3. Streamlit UI ---
st.title("💡 Tips for Success Chatbot")
st.write("Hello! I'm your Success Coach. What would you like to achieve? Ask me for tips on any topic!")

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Start the chat
chat = model.start_chat(history=st.session_state.chat_history)

# Display previous messages
for message in chat.history:
    role = "You" if message.role == "user" else "Success Coach"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Get user input
if user_prompt := st.chat_input("Ask for success tips..."):
    # Add user message to the chat display
    with st.chat_message("You"):
        st.markdown(user_prompt)
    
    # Send the message to the model and get the response
    with st.spinner("Thinking..."):
        try:
            response = chat.send_message(user_prompt)
            # Display the model's response
            with st.chat_message("Success Coach"):
                st.markdown(response.text)
        except Exception as e:
            st.error(f"An error occurred: {e}")

# Update the session state with the new history
st.session_state.chat_history = chat.history
