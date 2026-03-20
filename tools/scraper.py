import requests
from bs4 import BeautifulSoup

def scrape_website(url: str):
    try:
        url = url.strip()

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = [p.get_text() for p in soup.find_all("p")]
        text = " ".join(paragraphs)

        return text[:3000]

    except Exception as e:
        print(f"[SCRAPER ERROR] {e}")
        return ""