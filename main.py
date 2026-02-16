import asyncio
from scanner import AutoSQLiScanner
from report_generator import generate_report

if __name__ == "__main__":
    url = input("Enter target URL: ")

    scanner = AutoSQLiScanner(url)
    results, metrics = asyncio.run(scanner.scan())

    generate_report(results, metrics)

    print("Scan Complete. Report Generated.")
