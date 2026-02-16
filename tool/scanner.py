import aiohttp
import time
from payloads import SQLI_PAYLOADS
from urllib.parse import urlparse, parse_qs

async def scan_url(url, enable_post=False):

    results = []
    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    async with aiohttp.ClientSession() as session:

        baseline_resp = await session.get(url)
        baseline_text = await baseline_resp.text()
        baseline_len = len(baseline_text)

        # GET parameter testing
        for param in params:
            for payload in SQLI_PAYLOADS:
                test_params = params.copy()
                test_params[param] = payload

                start = time.time()
                async with session.get(url.split("?")[0], params=test_params) as resp:
                    text = await resp.text()
                    response_time = time.time() - start

                    vulnerable = False

                    if abs(len(text) - baseline_len) > 50:
                        vulnerable = True

                    if response_time > 4:
                        vulnerable = True

                    if "sql" in text.lower():
                        vulnerable = True

                    results.append({
                        "url": url,
                        "param": param,
                        "payload": payload,
                        "response_time": round(response_time,2),
                        "vulnerable": vulnerable
                    })

        # POST form testing
        if enable_post:
            for payload in SQLI_PAYLOADS:
                data = {"test": payload}

                start = time.time()
                async with session.post(url, data=data) as resp:
                    text = await resp.text()
                    response_time = time.time() - start

                    if "sql" in text.lower():
                        results.append({
                            "url": url,
                            "param": "POST",
                            "payload": payload,
                            "response_time": round(response_time,2),
                            "vulnerable": True
                        })

    return results
