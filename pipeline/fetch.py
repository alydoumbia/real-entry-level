"""Read the public job feeds of Greenhouse, Lever and Ashby. No keys or logins needed."""
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

NAMES = {"openai": "OpenAI", "elevenlabs": "ElevenLabs"}
AGENT = {"User-Agent": "real-entry-level (open source job research)"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=30) as r:
        return json.load(r)


def greenhouse(token):
    for j in get(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs?content=true")["jobs"]:
        yield {"id": f"gh-{token}-{j['id']}", "company": j.get("company_name") or token.title(), "title": j["title"],
               "location": (j.get("location") or {}).get("name", ""), "description": j.get("content", ""),
               "url": j["absolute_url"], "posted": (j.get("first_published") or j.get("updated_at") or "")[:10]}


def lever(token):
    for j in get(f"https://api.lever.co/v0/postings/{token}?mode=json"):
        cats = j.get("categories") or {}
        places = cats.get("allLocations") or [cats.get("location") or ""]
        body = j.get("description", "") + "".join(f"<h3>{x['text']}</h3>{x['content']}" for x in j.get("lists", [])) + j.get("additional", "")
        remote = "; Remote" if j.get("workplaceType") == "remote" and "remote" not in " ".join(places).lower() and j.get("country") in (None, "US") else ""
        yield {"id": f"lv-{token}-{j['id']}", "company": NAMES.get(token, token.title()), "title": j["text"], "location": "; ".join(places) + remote,
               "description": body, "url": j["hostedUrl"],
               "posted": datetime.fromtimestamp(j["createdAt"] / 1000, timezone.utc).strftime("%Y-%m-%d") if j.get("createdAt") else ""}


def ashby(token):
    for j in get(f"https://api.ashbyhq.com/posting-api/job-board/{token}")["jobs"]:
        if j.get("isListed") is False:
            continue
        places = [j.get("location") or ""] + [s.get("location", "") for s in j.get("secondaryLocations") or []]
        yield {"id": f"as-{token}-{j['id']}", "company": NAMES.get(token, token.title()), "title": j["title"], "location": "; ".join(p for p in places if p),
               "description": j.get("descriptionHtml", ""), "url": j["jobUrl"], "posted": (j.get("publishedAt") or "")[:10]}


SOURCES = {"greenhouse": greenhouse, "lever": lever, "ashby": ashby}


def fetch_all(companies):
    jobs, failed = [], []
    for source, tokens in companies.items():
        for token in tokens:
            try:
                found = list(SOURCES[source](token))
                jobs += found
                print(f"  {source}/{token}: {len(found)}")
            except (urllib.error.URLError, KeyError, ValueError, TimeoutError) as e:
                failed.append(f"{source}/{token}")
                print(f"  {source}/{token}: FAILED ({e})")
            time.sleep(1)
    return jobs, failed
