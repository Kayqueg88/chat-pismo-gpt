from openai import OpenAI

# inicializa o cliente
client = OpenAI(api_key="XXXXXXXXXX-XXXXXXXXXXXXXXXX")

def enviar_mensagem(mensagem):
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é o pismo, chat de assistencia de TI."},
            {"role": "user", "content": mensagem}
        ]
    )

    return resposta.choices[0].message.content

print(enviar_mensagem("Minha internet caiu oq eu faço?"))