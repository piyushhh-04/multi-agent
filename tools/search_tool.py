def web_search(query: str) -> str:
    mock_data = {
        "trends": (
            "AI in healthcare trends include predictive analytics, "
            "early disease detection, AI-powered diagnostics, robotic surgery, "
            "and personalized medicine."
        ),
        "examples": (
            "1. IBM Watson assists oncologists in cancer treatment planning. "
            "2. Google DeepMind detects eye diseases from retinal scans. "
            "3. Babylon Health provides AI-driven symptom checking and triage."
        ),
        "risks": (
            "Key risks include data privacy concerns, algorithmic bias, "
            "lack of explainability, over-reliance on AI, and regulatory challenges."
        ),
    }

    query_lower = query.lower()
    for key, value in mock_data.items():
        if key in query_lower:
            return value

    return "No specific data found for: " + query