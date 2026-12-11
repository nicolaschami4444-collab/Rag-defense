# Premier test : Python envoie une question au modèle local via Ollama.
import ollama

reponse = ollama.chat(
    model="ministral-3:8b",
    messages=[
        {"role": "user", "content": "Bonjour, qui es-tu ? Réponds en deux phrases."}
    ],
)

print(reponse.message.content)
