import json
import os

from openai import OpenAI


# Read configuration from environment variables. The values after the commas are
# defaults used when OPENAI_MODEL or OPENAI_BASE_URL is not set.
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")
BASE_URL = os.getenv(
    "OPENAI_BASE_URL",
    "https://llm-proxy.us-east-2.int.infra.intelligence.webex.com/openai/v1",
)
API_KEY = os.getenv("OPENAI_API_KEY")

# Stop immediately with a clear message instead of making an unauthenticated request.
if not API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Export the proxy token before running the agent."
    )

# The client sends requests to the internal OpenAI-compatible proxy.
client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    default_headers={"x-cisco-app": os.getenv("CISCO_APP_NAME", "my-app")},
)

print(f"Using endpoint: {BASE_URL}")
print(f"Using model: {MODEL}")


# This is the real Python function that the agent can choose to call.
# The data is hardcoded only to keep this learning example simple.
def get_weather(city: str) -> str:
    weather = {
        "delhi": "34°C and sunny",
        "mumbai": "29°C and rainy",
        "bengaluru": "24°C and cloudy",
    }

    # lower() makes city matching case-insensitive.
    return weather.get(city.lower(), "Weather information is unavailable")


# This schema describes get_weather to the model. It does not call the function.
# The model uses the name, description, and parameters to create a tool request.
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city",
                    }
                },
                "required": ["city"],
                "additionalProperties": False,
            },
            "strict": True,
        },
    }
]


def run_agent(user_message: str) -> str:
    # messages is the agent's short-term memory for this single request.
    messages = [
        {
            # The system message defines the agent's role and behavior.
            "role": "system",
            "content": (
                "You are a helpful weather assistant. "
                "Use get_weather whenever the user asks about weather."
            ),
        },
        {
            "role": "user",
            "content": user_message,
        },
    ]

    # The agent may call a tool and then call the model again with the result.
    # Limiting the loop to eight steps prevents accidental infinite loops.
    for _ in range(8):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            # "auto" lets the model decide whether it needs the weather tool.
            tool_choice="auto",
        )
        print(f"Model response: {response.choices[0].message}")
        assistant_message = response.choices[0].message

        # Save the model's response so later loop iterations have full context.
        messages.append(assistant_message.model_dump(exclude_none=True))

        # If no tool was requested, the model has produced the final answer.
        if not assistant_message.tool_calls:
            return assistant_message.content or ""

        # Execute every tool call requested by the model.
        for tool_call in assistant_message.tool_calls:
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            if function_name == "get_weather":
                result = get_weather(arguments["city"])
            else:
                result = f"Unknown tool: {function_name}"

            # Return the tool result to the model. On the next loop iteration,
            # the model reads this result and turns it into a natural-language answer.
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                }
            )

    raise RuntimeError("Agent exceeded the maximum number of steps")


question = input("You: ")
answer = run_agent(question)

print("Agent:", answer)
