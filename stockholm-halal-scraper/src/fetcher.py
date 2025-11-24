class Fetcher:
    def __init__(self, url):
        self.url = url

    def fetch_data(self):
        import requests
        response = requests.get(self.url)
        if response.status_code == 200:
            return response.text
        else:
            raise Exception(f"Failed to fetch data from {self.url}, status code: {response.status_code}")