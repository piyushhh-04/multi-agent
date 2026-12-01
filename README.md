# Multi-Agent AI Research Assistant

This is a small beginner-friendly multi-agent AI project.

It takes a user question, breaks it into smaller tasks, sends each task to the right worker, saves the results in memory, and then writes one final answer.

## What it has

- Planner agent: breaks the main request into smaller tasks
- Router agent: sends each task to either a tool or a research worker
- Research agent: uses the LLM for research-style answers
- Tool agent: uses a simple mock web search tool
- Memory layer: stores intermediate results
- Synthesizer agent: combines everything into a final response

## How to run

1. Make sure your virtual environment is active.
2. Set `GROQ_API_KEY` in your environment or in a `.env` file.
3. Run:

```bash
python main.py
```

The agents use Groq's `openai/gpt-oss-20b` model by default. To use another
model available to your Groq account, set `GROQ_MODEL` before running:

```bash
export GROQ_MODEL=your-available-model
python main.py
```

The Groq client automatically retries temporary rate-limit responses up to five
times. If the limit persists, wait for the account's token quota to reset and
try again.

## Project files

- `main.py` - starts the whole pipeline
- `agents/` - planner, router, researcher, and synthesizer agents
- `tools/search_tool.py` - simple mock search tool
- `memory.py` - stores results between steps

## Notes

This project is meant to show the multi-agent flow clearly and simply.