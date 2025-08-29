import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from multiagentsystem.agents.search_agent import run_search_agent
from multiagentsystem.agents.relevance_filter_agent import run_filter_agent
from multiagentsystem.agents.extraction_agent import run_extraction_agent
from multiagentsystem.agents.reasoning_agent import run_reasoning_agent


def classify_subject(question: str) -> str:
    question = question.lower()
    if any(word in question for word in ["cell", "organism", "photosynthesis", "evolution"]):
        return "biology"
    elif any(word in question for word in ["atom", "reaction", "compound", "element"]):
        return "chemistry"
    elif any(word in question for word in ["force", "motion", "energy", "gravity"]):
        return "physics"
    else:
        return "general"

def main():
    print("Science Query Assistant\n---------------------------")
    while True:
        question = input("Ask a science question (or type 'exit'): ")
        if question.lower() == 'exit':
            break

        subject = classify_subject(question)
        print(f"[Classifier] Identified subject: {subject}")


        try:
            results = run_search_agent(subject, question)
            best = run_filter_agent(results, question)
            full_answer = run_extraction_agent(best)
            final_response = run_reasoning_agent(question, full_answer)
            print("\nFinal Answer:\n", final_response)
        except Exception as e:
            print("Error:", e)


        answer = run_reasoning_agent(question, "")
        print("\nFinal Answer:\n", answer)


if __name__ == "__main__":
    main()
