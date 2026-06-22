from tools.search_tool import web_search
from agents.researcher import researcher_agent


def router_agent(client, tasks, memory):
    for task in tasks:
        task_text = str(task)
        task_lower = task_text.lower()

        if any(word in task_lower for word in ["search", "find", "look up", "retrieve"]):
            result = web_search(task_text)
            source = "tool_agent"
        else:
            result = researcher_agent(client, task_text, memory.get_all())
            source = "research_agent"

        print(f"  [{source}] {task_text[:50]}...")
        memory.save(task_text, result)