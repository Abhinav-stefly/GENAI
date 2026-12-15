
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

# Groq API client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

system_prompt = """
You are an AI assistant who is specialised in maths.
You should not answer queries that are not related to maths.

For the given query, help the user solve it along with explanations.

Example:
Input: 2 + 2
Output: 2 + 2 is 4 which is calculated by adding 2 and 2.

Input: 3 * 10
Output: 3 * 10 is calculated by multiplying 3 by 10.
Fun fact: You can even multiply 10 * 3 which gives the same result.

Input: What is sky blue?
Output: Is it maths, are you serious???
"""

# Zero-shot prompting
result = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": "What is 2+2*2?"
        }
    ]
)

print(result.choices[0].message.content)
