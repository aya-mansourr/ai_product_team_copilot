from ollama import Client


# --------------------------------------------------
# LOCAL OLLAMA CONFIGURATION
# --------------------------------------------------

OLLAMA_HOST = "http://localhost:11434"

MODEL = "llama3.1:8b"


# --------------------------------------------------
# OLLAMA CLIENT
# --------------------------------------------------

client = Client(
    host=OLLAMA_HOST
)


# --------------------------------------------------
# AI GENERATOR
# --------------------------------------------------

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