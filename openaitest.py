from openai import OpenAI
from config import apikey

# Create client
client = OpenAI(api_key=apikey)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": "Write an email to my boss for resignation"
        }
    ],
    temperature=0.7,
    max_tokens=256
)

print(response.choices[0].message.content)
