
import ollama

print("Welcome to My AI Chatbot!")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = ollama.chat(
        model="hf.co/bartowski/Llama-3.2-3B-Instruct-GGUF:Q4_K_M",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("Chatbot:", response["message"]["content"])
