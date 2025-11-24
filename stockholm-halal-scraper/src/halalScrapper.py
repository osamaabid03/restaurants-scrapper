import requests
from bs4 import BeautifulSoup
import csv
import time

# --- STEP 1: Define the TARGET_URL (HalalGuide for Stockholm) ---
# This URL is found via searching the internet for reliable directories.
TARGET_URL = "https://en.halalguide.me/stokgolm/restoran"

# --- STEP 2: Configure Headers ---
# A user-agent is necessary to make your scraper look like a real browser
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def scrape_halal_restaurants():
    """Fetches Halal restaurant data from the HalalGuide Stockholm page."""
    print(f"Starting scrape from: {TARGET_URL}")
    restaurants_data = []
    
    try:
        response = requests.get(TARGET_URL, headers=headers)
        response.raise_for_status() # Check for bad status codes

        soup = BeautifulSoup(response.text, 'html.parser')

        # --- STEP 3: Identify and Target Restaurant Containers ---
        # 🚨 MODIFICATION REQUIRED: These selectors must be confirmed by inspecting the
        # actual HalalGuide page structure, as the layout can change.
        # This is the best *guess* based on typical directory layouts:
        restaurant_containers = soup.find_all('div', class_='institution-card-body')
        if not restaurant_containers:
            print("❌ No listings found. Check the HTML selectors for the container class.")
            return

        for container in restaurant_containers:
            # Extract data using specific CSS selectors (requires inspection)
            
            # Placeholder for Restaurant Name
            name_tag = container.find('a', class_='institution-card-title')
            name = name_tag.text.strip() if name_tag else "N/A"

            # Placeholder for Address/Location
            # Directories often put the location/address in a separate smaller tag
            address_tag = container.find('div', class_='institution-card-location')
            address = address_tag.text.strip() if address_tag else "N/A"
            
            # Placeholder for Rating/Cuisine (look for specific tags/classes)
            cuisine_tag = container.find('span', class_='institution-card-type')
            cuisine = cuisine_tag.text.strip() if cuisine_tag else "N/A"

            restaurants_data.append([name, address, cuisine])
            
            # Wait to avoid overloading the server (polite scraping)
            time.sleep(0.5) 

        # --- STEP 4: Save the Data ---
        if restaurants_data:
            with open('stockholm_halal_restaurants.csv', 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Name', 'Address', 'Cuisine/Type']) # Header Row
                writer.writerows(restaurants_data)
            
            print(f"\n✅ Success! Scraped {len(restaurants_data)} restaurants and saved to 'stockholm_halal_restaurants.csv'.")
        else:
            print("Scraping finished, but no data was collected.")

    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching URL: {e}. Check your internet connection or if the site is blocking requests.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    scrape_halal_restaurants()