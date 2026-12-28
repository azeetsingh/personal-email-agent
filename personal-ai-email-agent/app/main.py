
import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "Explain the purpose of an AI email agent in three bullet points."
        }
    ]
)

print(response["message"]["content"])
