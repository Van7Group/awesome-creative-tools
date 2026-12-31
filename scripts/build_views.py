#!/usr/bin/env python3
"""Build the browsing pages from this repository's public VAN7 snapshot."""
import json
import re
import sys
from collections import defaultdict
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent


def pages():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    title = readme.splitlines()[0][2:]
    result = {}
    ids = set()
    urls = set()
    for dataset in ("tools", "styles"):
        source = ROOT / (dataset + ".json")
        if not source.is_file() and dataset == "styles":
            continue
        payload = json.loads(source.read_bytes())
        groups = defaultdict(list)
        for row in payload["items"]:
            key, link = str(row["id"]), row["url"]
            if key in ids or link in urls or urlsplit(link).scheme != "https":
                raise ValueError("Invalid or repeated entry " + key)
            ids.add(key)
            urls.add(link)
            groups[payload["categories"][row["cat"]]].append(row)
        gallery = dataset == "styles"
        label = "Style references" if gallery else "Directory"
        out = [f"# {title} / {label}", "", f"[Back to the list](README.md) · [JSON]({dataset}.json) · [VAN7 Storage](https://github.com/Van7Group/van7-storage)", ""]
        if gallery:
            out += ["Each link opens one example from the same visual collection. The examples are grouped by the first character of their title.", ""]
            groups = defaultdict(list)
            for row in payload["items"]:
                groups[row["name"][0].upper()].append(row)
        else:
            out += ["The full subject directory includes additional entries from VAN7 Storage. The README highlights selected tools and resources.", ""]
        for category, rows in sorted(groups.items()):
            out += ["<details>", f"<summary>{escape(category)} ({len(rows)})</summary>", ""]
            for row in sorted(rows, key=lambda r: r["name"].casefold()):
                name = escape(row["name"]).replace("[", "&#91;").replace("]", "&#93;")
                url = row["url"].replace("(", "%28").replace(")", "%29")
                out.append(f"- [{name}]({url})")
            out += ["", "</details>", ""]
        result["styles.md" if gallery else "catalog.md"] = "\n".join(out).rstrip() + "\n"
    for url in re.findall(r"^- \[.*?\]\((https://[^)]+)\) — ", readme, re.M):
        if url not in urls:
            raise ValueError("Selected entry missing from snapshot " + url)
    return result


if __name__ == "__main__":
    for filename, text in pages().items():
        path = ROOT / filename
        if "--check" in sys.argv:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                sys.exit("Regenerate " + filename)
        else:
            path.write_bytes(text.encode("utf-8"))
