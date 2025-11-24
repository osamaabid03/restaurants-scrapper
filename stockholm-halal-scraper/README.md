# Stockholm Halal Restaurants Scraper

This project is designed to scrape data on halal restaurants in Stockholm and export the information into a CSV file. 

## Project Structure

```
stockholm-halal-scraper
├── src
│   ├── scraper.py       # Main entry point for the scraping process
│   ├── fetcher.py       # Fetches HTML content from the target website
│   ├── parser.py        # Parses the fetched HTML content
│   ├── exporter.py      # Exports parsed data to a CSV file
│   └── utils.py         # Utility functions for data processing
├── tests
│   ├── test_fetcher.py  # Unit tests for the Fetcher class
│   ├── test_parser.py   # Unit tests for the Parser class
│   └── test_exporter.py # Unit tests for the Exporter class
├── data                 # Directory to store CSV outputs
├── .gitignore           # Files and directories to ignore in version control
├── requirements.txt     # Project dependencies
├── pyproject.toml       # Project configuration
└── README.md            # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd stockholm-halal-scraper
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the scraper, execute the following command:
```
python src/scraper.py
```

This will initiate the scraping process, fetch the halal restaurant data, parse it, and export it to a CSV file in the `data` directory.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License.
