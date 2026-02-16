import aiohttp
import asyncio
import time
from payloads import SQLI_PAYLOADS
from performance import PerformanceMonitor

class AutoSQLiScanner:

    def __init__(self, url):
        self.url = url
        self.results = []
        self.monitor = PerformanceMonitor()

    async def fetch(self, session, payload):
        try:
            start = time.time()
            async with session.get(self.url, params={"id": payload}) as response:
                text = await response.text()
                response_time = time.time() - start

                self.monitor.track()

                return {
                    "payload": payload,
                    "response_time": round(response_time, 2),
                    "length": len(text),
                    "status": response.status,
                    "content": text[:500]
                }
        except:
            return None

    async def scan(self):
        async with aiohttp.ClientSession() as session:
            baseline = await self.fetch(session, "1")
            baseline_length = baseline["length"]

            tasks = []
            for category in SQLI_PAYLOADS:
                for payload in SQLI_PAYLOADS[category]:
                    tasks.append(self.fetch(session, payload))

            responses = await asyncio.gather(*tasks)

            for res in responses:
                if res:
                    vulnerable = False

                    if abs(res["length"] - baseline_length) > 50:
                        vulnerable = True

                    if res["response_time"] > 4:
                        vulnerable = True

                    error_signatures = ["sql", "mysql", "syntax error", "database"]
                    for sig in error_signatures:
                        if sig in res["content"].lower():
                            vulnerable = True

                    res["vulnerable"] = vulnerable
                    self.results.append(res)

        self.monitor.stop()
        return self.results, self.monitor.get_metrics()
