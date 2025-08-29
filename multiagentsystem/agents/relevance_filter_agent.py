def run_filter_agent(results, query):
    # Simple relevance filter: choose top answer with accepted answer or high score
    sorted_results = sorted(results, key=lambda x: (x.get("is_answered", False), x.get("score", 0)), reverse=True)
    return sorted_results[0] if sorted_results else None
