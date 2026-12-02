import json
import sys
from urllib.error import HTTPError
from urllib.request import urlopen

base = sys.argv[1]
paused = len(sys.argv) > 2 and sys.argv[2] == "paused"


def check(path, expected_status, expected_body):
    try:
        response = urlopen(base + path, timeout=3)
    except HTTPError as error:
        response = error
    with response:
        actual = (response.status, json.load(response))
    expected = (expected_status, expected_body)
    if actual != expected:
        raise AssertionError(f"{path}: expected {expected}, got {actual}")
    print(f"PASS {path} -> {actual[0]}")


check("/", 200, {"message": "Hello, world!"})
check("/livez", 200, {"alive": True})
check("/readyz", 503 if paused else 200, {"ready": not paused})
check("/missing", 404, {"error": "not found"})
