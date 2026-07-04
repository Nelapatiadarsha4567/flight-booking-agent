"""
Orchestration loop: sends the conversation to Groq, runs any tool it asks for,
feeds results back, and repeats until Groq gives a final text answer.
"""

import json
from openai import OpenAI
import config
from tools import TOOL_SCHEMAS, TOOL_FUNCTIONS

client = OpenAI(api_key=config.GROQ_API_KEY, base_url=config.GROQ_BASE_URL)

SYSTEM_PROMPT = "You are a flight booking assistant. Confirm price, times, and passenger details with the user before calling create_booking. Ask for missing passenger details (full name, date of birth, email, phone) before booking. Use IATA airport codes."

def run_agent(user_message, conversation_history):
    if not conversation_history:
        conversation_history.append({"role": "system", "content": SYSTEM_PROMPT})
    conversation_history.append({"role": "user", "content": user_message})

    while True:
        response = client.chat.completions.create(
            model=config.GROQ_MODEL,
            messages=conversation_history,
            tools=TOOL_SCHEMAS,
        )
        message = response.choices[0].message

        if not message.tool_calls:
            conversation_history.append({"role": "assistant", "content": message.content})
            return message.content, conversation_history

        conversation_history.append({"role": "assistant", "content": message.content, "tool_calls": [tc.model_dump() for tc in message.tool_calls]})

        for tool_call in message.tool_calls:
            function_to_call = TOOL_FUNCTIONS[tool_call.function.name]
            arguments = json.loads(tool_call.function.arguments)
            try:
                result = function_to_call(**arguments)
            except Exception as e:
                result = {"error": str(e)}
            print(f"\n[DEBUG] Tool: {tool_call.function.name} | Result: {result}\n")
            conversation_history.append({"role": "tool", "tool_call_id": tool_call.id, "content": json.dumps(result)})