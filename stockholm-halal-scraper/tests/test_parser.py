import unittest
from src.parser import Parser

class TestParser(unittest.TestCase):

    def setUp(self):
        self.parser = Parser()

    def test_parse_data(self):
        html_content = "<html><body><div class='restaurant'><h2>Halal Restaurant 1</h2><p>Address 1</p></div></body></html>"
        expected_output = [{'name': 'Halal Restaurant 1', 'address': 'Address 1'}]
        result = self.parser.parse_data(html_content)
        self.assertEqual(result, expected_output)

    def test_parse_data_empty(self):
        html_content = "<html><body></body></html>"
        expected_output = []
        result = self.parser.parse_data(html_content)
        self.assertEqual(result, expected_output)

if __name__ == '__main__':
    unittest.main()