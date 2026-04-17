import requests
import json

class WebSearch:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = 'https://api.tavily.com/search'

    def search(self, query):
        url = f'{self.base_url}?query={query}&api_key={self.api_key}'
        response = requests.get(url)
        if response.status_code == 200:
            return self.handle_response(response.json())
        else:
            return self.mock_fallback()

    def handle_response(self, response_json):
        # Modify according to Tavily API response format
        results = response_json.get('results', [])
        # Process results as needed
        return results

    def mock_fallback(self):
        # Return some mock data when the API call fails
        return [{'title': 'Fallback Title', 'content': 'This is mock content.'}]

# Exercises 1
if __name__ == '__main__':
    api_key = 'your_api_key_here'
    web_search = WebSearch(api_key)
    print(web_search.search('example query'))

# Exercises 2 (just an example)
def run_exercise_2():
    # Your code for exercise 2
    pass

# Exercises 3 (just an example)
def run_exercise_3():
    # Your code for exercise 3
    pass

# Exercises 4 (just an example)
def run_exercise_4():
    # Your code for exercise 4
    pass