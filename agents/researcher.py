import os


def researcher_agent(client, task, context):
    if context:
        context_lines = []
        for key, value in context.items():
            context_lines.append(f"{key}: {value}")
        context_text = "\n".join(context_lines)
    else:
        context_text = "None"

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a research assistant. Use the provided context and your knowledge "
                    "to complete the given task. Be concise and factual."
                ),
            },
            {
                "role": "user",
                "content": f"Context so far:\n{context_text}\n\nTask: {task}",
            },
        ],
    )

    return response.choices[0].message.content.strip()