#!/usr/bin/env python3
"""OpenAI-compatible chat completion through EvoLink."""

import json
import os
import urllib.request


API_KEY = os.environ["EVOLINK_API_KEY"]
URL = "https://direct.evolink.ai/v1/chat/completions"

payload = {
    "model": os.environ.get("EVOLINK_MODEL", "gpt-5.4"),
    "messages": [
        {
            "role": "user",
            "content": "Write a concise checklist for migrating an OpenAI app to EvoLink.",
        }
    ],
}

request = urllib.request.Request(
    URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    method="POST",
)

with urllib.request.urlopen(request, timeout=120) as response:
    print(response.read().decode("utf-8"))
