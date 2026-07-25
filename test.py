from src.ollama_client import client

response = client.chat(
    model="phi3:latest",
    messages=[
        {
            "role": "user",
            "content": "Hello"
        }
    ]
)

print(response)