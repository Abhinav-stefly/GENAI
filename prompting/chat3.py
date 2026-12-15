from dotenv import load_dotenv
from groq import Groq
import os
import json

load_dotenv()

# Groq API client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
system_prompt ="""
You are an AI assistant who is expert in breaking down complex problems and then resolve it.

For the given user input, analyse the input and break down the problem step by step
Atleast think 5-6 steps on how to solve problems before solving it own

The step are you get a user input, you analyse, you think, you again think for several times and then return the output

Follow the steps in sequence that is  "analyse", "think", "output", "validate" and finally "result"

Rules:
1. Follow the strict JSON output as per Output schema
2. always perform only one step at the time and wait for next input
3. then perform the next step and again wait for next input to perform next step
3. carefully analyse the user query

Output Format :
{{step:"string", content "string"}}

Example:
Input: What is 2 + 2
Output : {{step :"analyse", content: "Alright ! The user is interested in maths query and perfrom airthemetic operations "}}
        {{step :"think", content:"To perform the addition, i must go from left to right adn add all operands"}}
        {{step: "output", content:"4"}}
        {{step:"validate", content:"seems like 4 is correct ans for 2+2"}}
        {{step:"result",content:" 2+2 is 4 and that is calculated by adding all numbers}}
 """
messages = [
    {"role": "system","content": system_prompt}
]

query= input("> ")
messages.append({"role" : "user", "content":query})
while True:
    response = client.chat.completions.create(
         model="openai/gpt-oss-120b",
         response_format={"type":"json_object"},
        messages=messages
    )
    parsed_response= json.loads(response.choices[0].message.content)
    messages.append({"role": "assistant", "content": json.dumps(parsed_response)})    
        
    if parsed_response.get("step")!="output":
          print(f"brain: {parsed_response.get("content")}")
          continue
        
    print(f"end : {parsed_response.get("content")}")   
    break;
    

"""
result = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    response_format={"type":"json_object"},
    messages=[
        {"role":"system", "content": system_prompt},
        {"role": "user", "content":" what is 3 + 4*5"},
         {"role": "assistant", "content":json.dumps({"step":"analyse","content":"The user asks for the result of the arithmetic expression 3 + 4*5. This requires applying order of operations (PEMDAS/BODMAS), multiplying before adding."})},
          {"role":"assistant", "content": json.dumps({"step":"think","content":"To solve, first compute the multiplication 4*5 = 20, then add the result to 3, yielding 3 + 20 = 23."})} # zero shot prompting
    ]
)
print(result.choices[0].message.content)
"""