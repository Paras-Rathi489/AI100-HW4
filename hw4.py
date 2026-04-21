import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# Experiment 1:
print("=== Experiment 1: Factual Question ===")
response1 = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ]
)
print("Answer:", response1.choices[0].message.content)
print("Tokens used:", response1.usage)

# Experiment 2: 
print("\n=== Experiment 2: Creative Prompt ===")
response2 = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Write a haiku about programming."}
    ]
)
print("Answer:", response2.choices[0].message.content)
print("Finish reason:", response2.choices[0].finish_reason)

# Experiment 3:
print("\n=== Experiment 3: Using a System Prompt ===")
response3 = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a pirate. Answer everything like a pirate."},
        {"role": "user", "content": "Explain what machine learning is."}
    ]
)
print("Answer:", response3.choices[0].message.content)
print("Model used:", response3.model)