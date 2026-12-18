from dotenv import load_dotenv
import json
import requests
from groq import Groq
import os

load_dotenv()

# Groq API client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def get_weather(city : str):
    print("tool call : get_weather")

    url = f"https://wttr.in/{city}?format=%C+%t"
    response= requests.get(url, timeout=10)

    if response.status_code == 200:
        return f"The weather is {city} is {response.text} "
    
    return "something went wrong"

def run_command(command):
    result = os.system(command=command.replace("touch", "type nul >"))
    return result

print (run_command("dir"))

available_tools = {
    "get_weather" :{
        "fn" : get_weather,
        "description" : "take the city name as an output and returns the weather for the city"
    },

    "run_command" :{
        "fn" : run_command,
        "description" : "takes the command on input to exceute on system and return output"
    }
}

system_prompt ="""
you are an helpful Ai asisstant who is specialised in resolving user query.
You works on start,plan,action and observe mode.
For the given user query and tools available, plan the steps by step exceution based on planning.
select the relevant tools from the available tools, and based on the tools selection, you perform the action to call the tool.
Wait for the observation and based on the observation from the tool call resolve the user query.

Rules:
- Follow the Output JSON format
- Always perform the only one step at the time and wait for next step
- then perform the next step and again wait for next input to perform next step
- carefully analyse the user query

Available tools:
get_weather = take the city name as an output and returns the weather for the city
run_command = takes the command on input to exceute on system and return output

Output JSON Format:
{{
"step":"string",
"content":"string",
"function":"The name of the function if step is action",
"input":"The input parameter for the Function"
}}

Example:
User Query: What is the weather of newyork ?
Output :{{"step":"plan", "content":"The user is interested in user data of newyork"}}
Output :{{"step":"plan", "content":"From the available tools, i should call the get_weather"}}
Output :{{"step":"action", "function":"get_weather", "input" : "new York"}}
Output :{{"step":"observe", "output" :"12 degree cel"}}
Output :{{"step":"output", "content":"The weather for the New York seems to be 12 degree celcius"}}

IMPORTANT:
Return only ONE valid JSON object per response

"""

messages =[
    {"role": "system", "content": system_prompt}
]
user_query = input(">")


messages.append({"role":"user", "content":user_query})

while True:
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        response_format={"type":"json_object"}

    )
    parsed_output = json.loads(response.choices[0].message.content)
    messages.append({"role":"assistant", "content":json.dumps(parsed_output)})

    if parsed_output.get("step") == "plan":
        print(f"brain :{parsed_output.get("content")}")
        continue

    if parsed_output.get("step") == "action":
        tool_name = parsed_output.get("function")
        tool_input = parsed_output.get("input")

        if available_tools.get(tool_name, False) != False:
          output = available_tools[tool_name].get("fn")(tool_input)
          messages.append({"role" :"assistant", "content" : json.dumps({"role" : "observe", "output" : output})})
          continue

    if parsed_output.get("step") == "output":
        print(f"result : {parsed_output.get("content")}")
        break;





