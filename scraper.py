from urllib.parse import urlparse
import ipaddress
import socket
import requests
import pandas as pd
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "WebScopePortfolioBot/1.0 (educational project; contact: example@example.com)"
}

def _validate_public_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("Enter a valid http:// or https:// URL.")
    host = parsed.hostname.lower()
    if host in ("localhost",) or host.endswith(".local"):
        raise ValueError("Local/private network addresses are not allowed.")
    try:
        addresses = socket.getaddrinfo(host, None)
        for item in addresses:
            ip = ipaddress.ip_address(item[4][0])
            if not ip.is_global:
                raise ValueError("The URL resolves to a non-public network address.")
    except socket.gaierror:
        raise ValueError("The website hostname could not be resolved.")
    return url

def scrape_website(url: str, max_items: int = 200, include_tables: bool = True):
    url = _validate_public_url(url)
    response = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=True)
    response.raise_for_status()
    if len(response.content) > 5_000_000:
        raise ValueError("Page is larger than the 5 MB safety limit.")
    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()

    rows = []
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    if title:
        rows.append({"type": "Page title", "text": title, "url": url})

    for tag in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        text = tag.get_text(" ", strip=True)
        if text:
            rows.append({"type": "Heading", "text": text, "url": url})

    for tag in soup.find_all("p"):
        text = tag.get_text(" ", strip=True)
        if text:
            rows.append({"type": "Paragraph", "text": text, "url": url})

    for tag in soup.find_all("a", href=True):
        label = tag.get_text(" ", strip=True) or "[No link text]"
        rows.append({"type": "Link", "text": label, "url": requests.compat.urljoin(url, tag["href"])})

    if include_tables:
        for table_index, table in enumerate(soup.find_all("table"), start=1):
            for row_index, tr in enumerate(table.find_all("tr"), start=1):
                cells = [cell.get_text(" ", strip=True) for cell in tr.find_all(["th", "td"])]
                if any(cells):
                    rows.append({
                        "type": "Table row",
                        "text": " | ".join(cells),
                        "url": f"{url}#table-{table_index}-row-{row_index}"
                    })

    rows = rows[:max_items]
    df = pd.DataFrame(rows, columns=["type", "text", "url"])
    info = {"url": response.url, "status_code": response.status_code,
            "content_type": response.headers.get("Content-Type", "unknown")}
    return df, info

def load_sample_data():
    return pd.DataFrame([
        {"type":"Page title","text":"Example Domain","url":"https://example.com"},
        {"type":"Heading","text":"Example Domain","url":"https://example.com"},
        {"type":"Paragraph","text":"This domain is for use in illustrative examples in documents.","url":"https://example.com"},
        {"type":"Link","text":"More information","url":"https://www.iana.org/domains/example"},
        {"type":"Heading","text":"Web data collection","url":"https://example.com/demo"},
        {"type":"Paragraph","text":"Sample record for demonstrating the WebScope dashboard.","url":"https://example.com/demo"},
        {"type":"Link","text":"Documentation","url":"https://www.python.org"},
        {"type":"Table row","text":"Product | Category | Price","url":"https://example.com/demo#table-1-row-1"},
    ])
