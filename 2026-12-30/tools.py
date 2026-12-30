import json

import requests


def calculator(a, b, operation):
    if operation == "add":
        return {"result": a + b}
    if operation == "subtract":
        return {"result": a - b}
    if operation == "multiply":
        return {"result": a * b}
    if operation == "divide":
        if b == 0:
            return {"error": "Cannot divide by zero"}
        return {"result": a / b}
    return {"error": "Unknown operation"}


def get_weather(city, country_code=None):
    search = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1, "countryCode": country_code},
        timeout=10,
    ).json()
    if "results" not in search:
        return {"error": "City not found"}
    place = search["results"][0]

    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,wind_speed_10m",
        },
        timeout=10,
    ).json()
    return {
        "city": place["name"],
        "country": place.get("country"),
        "temperature_c": weather["current"]["temperature_2m"],
        "wind_kmh": weather["current"]["wind_speed_10m"],
    }


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Add, subtract, multiply or divide two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {"type": "string", "enum": ["add", "subtract", "multiply", "divide"]},
                },
                "required": ["a", "b", "operation"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather of a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name, for example Kochi"},
                    "country_code": {"type": "string", "description": "Two letter code, for example IN"},
                },
                "required": ["city"],
            },
        },
    },
]


def run_tool(name, arguments):
    try:
        args = json.loads(arguments)
        if name == "calculator":
            return calculator(float(args["a"]), float(args["b"]), args["operation"])
        if name == "get_weather":
            return get_weather(args["city"], args.get("country_code"))
        return {"error": "Unknown tool"}
    except Exception as error:
        return {"error": f"Tool failed: {error!r}"}


def chat_with_tools(client, model, messages, temperature=0, max_tokens=1024):
    messages = list(messages)
    used = []
    for _ in range(4):
        reply = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=temperature,
            max_completion_tokens=max_tokens,
            reasoning_effort="low",
        ).choices[0].message

        if not reply.tool_calls:
            return reply.content or "I couldn't generate a response.", used

        calls = [call.model_dump() for call in reply.tool_calls]
        messages.append({"role": "assistant", "content": reply.content or "", "tool_calls": calls})

        for call in reply.tool_calls:
            name, arguments = call.function.name, call.function.arguments
            output = run_tool(name, arguments)
            used.append({"tool": name, "arguments": arguments, "output": output})
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(output)})

    return "I could not finish this with the tools. Please try a simpler question.", used