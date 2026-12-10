# Python script to demonstrate basic scraping
# 1. Import the required modules
import requests
from bs4 import BeautifulSoup
import time

# 2. Set a polite user agent
headers = {
   'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Cui-Learning-Scraper/1.0'
}

# 3. Target URL ( using a very scrape-friendly practice page for learning)
url = "https://books.toscrape.com/" # ⬅ Excellent free training site

# 4. Make the request
try:
   response = requests.get(url, headers=headers, timeout=10)
   response.raise_for_status() # raises error for bad status codes
except requests.RequestException as e:
   print(f"Request failed: {e}")
   exit()

# 5. Parse the HTML
soup = BeautifulSoup(response.text, 'html.parser')

# --------------------------------------------------------------
# ☺ Now the fun part - extracting data
# --------------------------------------------------------------
# Sample 1: Get the page title
page_title = soup.title.string.strip()
print(f"Page title: {page_title}\n")

# Sample 2: Find all books titles (they're in <h3> -> <a> tags)
books = soup.find_all("h3")

print(f"First 8 book titles:")
for book in books[:8]:
   title = book.a["title"]    # title attribute is cleanest
   print(f"* {title}")

# Sample 3: Get prices (use CSS class attribute class = "price_color")
prices = soup.find_all("p", class_="price_color")

print("\nCorresponding prices:")
for price in prices[:8]:
   print(f"* {price.get_text().strip()}")

time.sleep(1.5) # <- Polite delay if you're going to request more pages

