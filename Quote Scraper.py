#71th github project --> Quote Scraper
print('----------Quote Scraper---------')
import requests
from bs4 import BeautifulSoup


def fetch_page(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page: {e}")
        return None


def parse_quotes(html):
    soup = BeautifulSoup(html, "html.parser")
    quote_blocks = soup.find_all("div", class_="quote")
    
    quotes = []
    for block in quote_blocks:
        text = block.find("span", class_="text").get_text(strip=True)
        author = block.find("small", class_="author").get_text(strip=True)
        quotes.append(f'"{text}" - {author}')
        
    return quotes


def main():
    print("QUOTE SCRAPER")
    
    url = "http://quotes.toscrape.com/"
    html = fetch_page(url)
    
    if not html:
        return
        
    quotes = parse_quotes(html)
    
    if not quotes:
        print("No quotes found.")
        return
        
    filename = "quotes.txt"
    with open(filename, "w", encoding="utf-8") as f:
        for quote in quotes:
            f.write(quote + "\n\n")
            
    print(f"Successfully scraped {len(quotes)} quotes to '{filename}'.")


main()