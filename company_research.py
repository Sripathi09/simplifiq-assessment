import requests
from bs4 import BeautifulSoup

def get_company_info(url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Website Title
        title = soup.title.text.strip() if soup.title else "No title found"

        # Website Description
        description = "No company description found."

        meta = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        if not meta:
            meta = soup.find(
                "meta",
                attrs={"property": "og:description"}
            )

        if meta:
            description = meta.get(
                "content",
                "No description found"
            )

        return {
            "title": title,
            "description": description
        }

    except Exception as e:

        return {
            "title": "Website not reachable",
            "description": str(e)
        }