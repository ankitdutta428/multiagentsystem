# multiagentsystem/prompts/prompt_template.py

search_prompt = """
You are a search agent. Given the user question below, generate a precise StackExchange search query.

User Question: "{question}"
"""

relevance_prompt = """
You are a relevance evaluator. Given a user query and an answer, decide if the answer is relevant.

User Question: "{question}"
Answer: "{answer}"
Is the answer relevant? Return Yes or No.
"""

extraction_prompt = """
You are an extraction agent. Extract the key points and explanation from the given answer.

Answer: "{answer}"
"""

reasoning_prompt = """
You are a reasoning agent. Given a processed answer, analyze and summarize the solution with any necessary additions.

Processed Answer: "{processed_answer}"
"""
