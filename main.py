import os
from groq import Groq

from memory import Memory
from agents.planner import planner_agent
from agents.router import router_agent
from agents.synthesizer import synthesizer_agent

def load_env_file():
    env_path = ".env"

    if not os.path.exists(env_path):
        return

    with open(env_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


load_env_file()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise SystemExit("Please set GROQ_API_KEY in your environment or in a .env file.")

client = Groq(api_key=api_key, max_retries=5)

def run(query):
    print("\n🔍 User Query:", query)

    print("\n📋 Planner Agent: breaking query into simple tasks...")
    tasks = planner_agent(client, query)
    for i, t in enumerate(tasks, 1):
        print(f"  {i}. {t}")

    memory = Memory()

    print("\n⚙️  Router: sending tasks to the right worker...")
    router_agent(client, tasks, memory)

    print("\n✍️  Synthesizer: putting everything together...")
    final = synthesizer_agent(client, query, memory.get_all())

    print("\n" + "="*60)
    print("📄 FINAL ANSWER")
    print("="*60)
    print(final)

if __name__ == "__main__":
    sample_query = (
        "Research the impact of AI in healthcare and give me: key trends, "
        "3 real-world examples, risks, and a final summary."
    )
    run(sample_query)