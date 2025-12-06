from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()  

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODELO = "llama-3.3-70b-versatile"

print("✨ Chatbot da Camila iniciado! \n Digite 'sair' para encerrar. \n")

mensagens = []

while True:
    usuario = input("Você: ")

    if usuario.lower() == "sair":
        print("Chatbot: Até mais! ✨")
        break

    mensagens.append({"role": "user", "content": usuario})

    resposta = client.chat.completions.create(
        model=MODELO,
        messages=mensagens
    )

    bot_reply = resposta.choices[0].message.content
    print("Chatbot:", bot_reply)

    mensagens.append({"role": "assistant", "content": bot_reply})
