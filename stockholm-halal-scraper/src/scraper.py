import requests
from fetcher import Fetcher
from parser import Parser
from exporter import Exporter

def main():
    url = "https://example.com/halal-restaurants-stockholm"  # Replace with the actual URL
    fetcher = Fetcher()
    parser = Parser()
    exporter = Exporter()

    # Fetch data
    html_content = fetcher.fetch_data(url)

    # Parse data
    halal_restaurants = parser.parse_data(html_content)

    # Export data to CSV
    exporter.export_to_csv(halal_restaurants, 'data/halal_restaurants_stockholm.csv')

if __name__ == "__main__":
    main()