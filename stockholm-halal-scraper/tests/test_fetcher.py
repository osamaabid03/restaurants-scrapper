import unittest
from src.fetcher import Fetcher

class TestFetcher(unittest.TestCase):

    def setUp(self):
        self.fetcher = Fetcher()

    def test_fetch_data(self):
        url = "http://example.com/halal-restaurants-stockholm"
        response = self.fetcher.fetch_data(url)
        self.assertIsNotNone(response)
        self.assertIn("<html>", response)  # Check if the response contains HTML

if __name__ == "__main__":
    unittest.main()