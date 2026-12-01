import os


def synthesizer_agent(client, original_query, memory):
    parts = []
    for key, value in memory.items():
        parts.append(f"### {key}\n{value}")
    context_text = "\n\n".join(parts)

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a final report writer. Using the research results provided, "
                    "write a structured, coherent, and complete answer to the original query. "
                    "Use clear headings and flowing prose. Do not just copy-paste the results."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Original Query: {original_query}\n\n"
                    f"Research Results:\n{context_text}"
                ),
            },
        ],
    )

    return response.choices[0].message.content.strip()