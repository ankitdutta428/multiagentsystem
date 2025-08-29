import requests

def search_stackexchange(query, site='stackoverflow', max_results=5):
    """
    Search StackExchange for a given query.

    Args:
        query (str): The search query.
        site (str): StackExchange site to search (default: 'stackoverflow').
        max_results (int): Max number of results to return.

    Returns:
        list: A list of dictionaries containing question titles and links.
    """

    url = "https://api.stackexchange.com/2.3/search/advanced"
    params = {
        'order': 'desc',
        'sort': 'relevance',
        'q': query,
        'site': site,
        'filter': 'withbody',   
        'pagesize': max_results
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        items = response.json().get("items", [])
        return items
    except requests.RequestException as e:
        print(f"Error during StackExchange API request: {e}")
        return []

def get_answers(question_id, site='stackoverflow'):
    """
    Fetch answers for a given question ID.

    Args:
        question_id (int): The ID of the question.
        site (str): StackExchange site.

    Returns:
        list: List of answer bodies (HTML).
    """
    url = f"https://api.stackexchange.com/2.3/questions/{question_id}/answers"
    params = {
        'order': 'desc',
        'sort': 'votes',
        'site': site,
        'filter': 'withbody'
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        items = response.json().get("items", [])
        return [answer['body'] for answer in items]
    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch answers: {e}")
        return []