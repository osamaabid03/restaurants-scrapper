class Exporter:
    def __init__(self, filename):
        self.filename = filename

    def export_to_csv(self, data):
        import csv

        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Name', 'Address', 'Cuisine', 'Rating'])  # Header row
            for restaurant in data:
                writer.writerow([restaurant['name'], restaurant['address'], restaurant['cuisine'], restaurant['rating']])