
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Ollama AI Chatbot",
    page_icon="🤖"
)

# Title
st.title("🤖 My AI Chatbot")
st.write("Ask anything using your local Llama AI model!")

# Ollama API
url = "http://localhost:11434/api/generate"

model_name = "hf.co/bartowski/Llama-3.2-3B-Instruct-GGUF:Q4_K_M"

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Type your question here...")

if question:
    # Display user question
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):
            data = {
                "model": model_name,
                "prompt": question,
                "stream": False
            }

            try:
                response = requests.post(
                    url,
                    json=data,
                    timeout=180
                )

                response.raise_for_status()
                result = response.json()
                answer = result["response"]

            except requests.exceptions.RequestException as e:
                answer = f"Connection error: {e}"

            except (ValueError, KeyError):
                answer = "Could not read the AI response."

            st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
