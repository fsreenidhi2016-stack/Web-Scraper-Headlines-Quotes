import requests
import json
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from collections import Counter

# Website details
BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "StudentLearningProject/1.0"
}


# Scrape quotes
def scrape_quotes():
    url = BASE_URL
    quotes = []

    print("Starting Web Scraper...")

    while url:
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            for item in soup.select("div.quote"):
                text = item.select_one("span.text")
                author = item.select_one("small.author")

                if text and author:
                    tags = [
                        tag.get_text(strip=True)
                        for tag in item.select("a.tag")
                    ]

                    quotes.append({
                        "text": text.get_text(strip=True),
                        "author": author.get_text(strip=True),
                        "tags": tags
                    })

            print("Page scraped successfully!")

            next_page = soup.select_one("li.next a")

            if next_page:
                url = urljoin(url, next_page["href"])
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as e:
            print("Network Error:", e)
            break

    return quotes


# Save JSON file
def save_json(quotes):
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Quotes saved to quotes.json")


# Save text file
def save_text(quotes):
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for i, quote in enumerate(quotes, 1):
            file.write(f"Quote {i}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n\n")

    print("Quotes saved to quotes.txt")


# Display summary
def show_summary(quotes):
    print("\n===== SCRAPING SUMMARY =====")
    print("Total Quotes:", len(quotes))

    if quotes:
        authors = Counter(
            q["author"] for q in quotes
        )

        tags = Counter(
            tag for q in quotes for tag in q["tags"]
        )

        print(
            "Most Quoted Author:",
            authors.most_common(1)[0][0]
        )

        if tags:
            print(
                "Most Common Tag:",
                tags.most_common(1)[0][0]
            )


# Main program
def main():
    quotes = scrape_quotes()

    if quotes:
        save_json(quotes)
        save_text(quotes)
        show_summary(quotes)
    else:
        print("No quotes were collected.")


# Run program
if __name__ == "__main__":
    main()
