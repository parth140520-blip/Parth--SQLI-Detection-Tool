import aiohttp
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

async def crawl(base_url, depth):
    visited = set()
    to_visit = [base_url]

    async with aiohttp.ClientSession() as session:
        for _ in range(depth):
            new_links = []
            for url in to_visit:
                if url in visited:
                    continue
                visited.add(url)

                try:
                    async with session.get(url) as resp:
                        html = await resp.text()
                        soup = BeautifulSoup(html, "html.parser")

                        for link in soup.find_all("a", href=True):
                            full_url = urljoin(base_url, link["href"])
                            if urlparse(full_url).netloc == urlparse(base_url).netloc:
                                new_links.append(full_url)
                except:
                    pass

            to_visit = new_links

    return list(visited)
