import json
import os


def planner_agent(client, user_query):
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a planner. Break the user query into a list of small tasks. "
                    "Respond ONLY with a JSON array of exactly 4 strings. No explanation, no markdown."
                ),
            },
            {"role": "user", "content": user_query},
        ],
    )

    raw_text = response.choices[0].message.content.strip()

    try:
        tasks = json.loads(raw_text)
    except json.JSONDecodeError:
        tasks = [user_query]

    return tasks