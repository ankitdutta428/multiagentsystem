import requests

def run_extraction_agent(answer_info):
    question_id = answer_info.get("question_id")
    url = f"https://api.stackexchange.com/2.3/questions/{question_id}/answers?order=desc&sort=votes&site=biology&filter=withbody"
    response = requests.get(url)
    answers = response.json().get("items", [])
    return answers[0]["body"] if answers else "Answer not available."
