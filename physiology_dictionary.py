"""Physiology dictionary: type a term, get its description from Wikipedia."""

import json
import textwrap
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

API = "https://en.wikipedia.org/api/rest_v1/page/summary/"
HEADERS = {"User-Agent": "PhysiologyDictionary/1.0 (student project)"}


def get_definition(term):
    """Return the text to show for a term."""
    url = API + quote(term.replace(" ", "_"), safe="")
    try:
        with urlopen(Request(url, headers=HEADERS), timeout=10) as response:
            data = json.load(response)
    except HTTPError as error:
        if error.code == 404:
            return "Term not found. Check the spelling."
        return f"Wikipedia returned an error ({error.code}). Try again later."
    except (URLError, TimeoutError):
        return "Could not connect. Check your internet connection."

    if data.get("type") == "disambiguation":
        return "This word has several meanings. Try a more specific term."

    title = data.get("title", term)
    extract = data.get("extract") or "No description available."
    return f"{title}\n\n{textwrap.fill(extract, width=80)}"


def main():
    print("Physiology Dictionary (type 'exit' to quit)")
    while True:
        term = input("\nEnter a term: ").strip()
        if term.lower() in ("exit", "quit"):
            break
        if term:
            print("\n" + get_definition(term))


if __name__ == "__main__":
    main()
