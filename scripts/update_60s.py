#!/usr/bin/env python3
import json
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

BEIJING = timezone(timedelta(hours=8))
URL_TEMPLATES = [
    "https://cdn.jsdmirror.com/gh/vikiboss/60s-static-host@main/static/60s/{date}.json",
    "https://cdn.jsdelivr.net/gh/vikiboss/60s-static-host@main/static/60s/{date}.json",
    "https://60s-static.viki.moe/60s/{date}.json",
    "https://raw.githubusercontent.com/vikiboss/60s-static-host/main/static/60s/{date}.json",
]

def fetch(date_str):
    for template in URL_TEMPLATES:
        url = template.format(date=date_str)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "60s-wechat-relay/1.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data.get("news"), list) and data["news"]:
                print("OK " + url)
                return data
        except Exception as exc:
            print("FAIL " + url + ": " + str(exc), file=sys.stderr)
    return None

def format_text(data):
    lines = ["【每天60秒读懂世界】" + str(data.get("date", "")), ""]
    for i, item in enumerate(data["news"], 1):
        lines.append(str(i) + ". " + str(item).strip())
    tip = (data.get("tip") or "").strip()
    if tip:
        lines += ["", "【微语】" + tip]
    return "\n".join(lines) + "\n"

def main():
    today = datetime.now(BEIJING).date()
    for offset in (0, 1):
        date_str = (today - timedelta(days=offset)).isoformat()
        data = fetch(date_str)
        if data:
            text = format_text(data)
            with open("latest.txt", "w", encoding="utf-8") as fh:
                fh.write(text)
            print(text)
            return 0
    print("No data from any mirror; keeping previous latest.txt", file=sys.stderr)
    return 1

if __name__ == "__main__":
    sys.exit(main())
