# Web Scraper for Headlines & Quotes

## About
This is a Python-based web scraping project that collects quotes, author names, and tags from a website.

## Website Used
https://quotes.toscrape.com/

Quotes to Scrape is a practice website created for learning web scraping.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Features
- Fetches website pages.
- Extracts quotes and author names.
- Collects tags for each quote.
- Handles multiple pages using pagination.
- Uses a 1-second delay between requests.
- Handles network errors and timeouts.
- Saves scraped data in JSON format.
- Saves quotes in a readable text file.
- Displays a summary of collected quotes.

## Requirements
- Python 3
- Requests
- BeautifulSoup4

## Installation
Install the required libraries:

pip install requests beautifulsoup4

## Project Files
- scraper.py – Main Python scraping program.
- quotes (1).json – Scraped data in JSON format.
- quotes.txt – Scraped data in text format.

## How to Run
1. Install the required libraries.
2. Run scraper.py using Python.
3. The program collects quotes from the website.
4. The results are saved in JSON and text files.
5. A summary displays the total quotes, most quoted author, and most common tag.

## Responsible Scraping
This project uses Quotes to Scrape, a website designed for practicing web scraping.

A timeout and a 1-second delay between pages are used to avoid sending requests too frequently.

## Author
Sreenidhi F
