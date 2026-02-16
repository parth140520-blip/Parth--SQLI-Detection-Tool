#!/usr/bin/env python3

import argparse
import asyncio
from colorama import Fore, Style, init
from crawler import crawl
from scanner import scan_url
from reporter import generate_report

init(autoreset=True)

def banner():
    print(Fore.CYAN + """
    ===============================
       AutoSQLiPro - Advanced Scanner
    ===============================
    """)

async def main():
    banner()

    parser = argparse.ArgumentParser(description="Advanced SQLi Detection Tool")
    parser.add_argument("-u", "--url", required=True, help="Target URL")
    parser.add_argument("-d", "--depth", type=int, default=1, help="Crawl Depth")
    parser.add_argument("--post", action="store_true", help="Enable POST testing")
    args = parser.parse_args()

    print(Fore.YELLOW + f"[+] Crawling target: {args.url}")

    urls = await crawl(args.url, args.depth)

    print(Fore.GREEN + f"[+] Discovered {len(urls)} URLs")

    results = []

    for url in urls:
        print(Fore.BLUE + f"[+] Scanning: {url}")
        result = await scan_url(url, args.post)
        results.extend(result)

    generate_report(results)

    print(Fore.GREEN + "\n[✓] Scan Completed. Report Generated.")

if __name__ == "__main__":
    asyncio.run(main())
