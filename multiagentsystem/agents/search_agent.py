from utils.stackexchange import search_stackexchange
from utils.config import STACKEXCHANGE_SITE_MAP

def run_search_agent(subject, question):
    site = STACKEXCHANGE_SITE_MAP.get(subject)
    if not site:
        raise ValueError("Unsupported subject")

    results = search_stackexchange(query = question, site = site, max_results = 5)
    return results

