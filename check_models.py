from groq import Groq

# Replace with your Groq API key
client = Groq(api_key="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")

models = client.models.list()

for m in models.data:
    print(m.id)