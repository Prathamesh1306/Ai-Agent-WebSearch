from serpapi import GoogleSearch

def serpapi_search(query, api_key):
    try:
        params = {
            "engine": "google",
            "q": query,
            "api_key": api_key,
            "num": 5
        }

        search = GoogleSearch(params)
        results = search.get_dict()
        
        organic_results = results.get("organic_results", [])

        if not organic_results:
            return "No results found."
        
        output = ""
        for i, result in enumerate(organic_results, 1):
            title = result.get("title", "")
            link = result.get("link", "")
            snippet = result.get("snippet", "")
            output += f"{i}. {title}\n{snippet}\n{link}\n\n"

        return output.strip()

    except Exception as e:
        return f"An error occurred: {str(e)}"
