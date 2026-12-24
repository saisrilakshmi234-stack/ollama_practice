
import requests

url = "http://localhost:11434/api/generate"

print("===== OLLAMA API CHATBOT =====")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    data = {
        "model": "hf.co/bartowski/Llama-3.2-3B-Instruct-GGUF:Q4_K_M",
        "prompt": question,
        "stream": False
    }

    response = requests.post(url, json=data)

    result = response.json()

    if "response" in result:
        print("\nChatbot:", result["response"])
    else:
        print("\nError:", result)
