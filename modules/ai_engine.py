from ollama import Client

client = Client(host="http://localhost:11434")

MODEL = "gpt-oss:20b-cloud"


def generate(prompt):

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]