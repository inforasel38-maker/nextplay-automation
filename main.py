import os, json, requests
from pathlib import Path

BLOG_ID = os.environ["BLOG_ID"]
CLIENT_ID = os.environ["GOOGLE_CLIENT_ID"]
CLIENT_SECRET = os.environ["GOOGLE_CLIENT_SECRET"]
REFRESH_TOKEN = os.environ["GOOGLE_REFRESH_TOKEN"]
PUBLISH_LIVE = os.getenv("PUBLISH_LIVE", "false").lower() == "true"

STATE = Path("posted_ids.json")
APPROVED = Path("approved_movies.json")

def get_access_token():
    r = requests.post(
        "https://oauth2.googleapis.com/token",
        data={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "refresh_token": REFRESH_TOKEN,
            "grant_type": "refresh_token",
        },
        timeout=30,
    )
    r.raise_for_status()
    return r.json()["access_token"]

def load_json(path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    movies = load_json(APPROVED, [])
    posted = set(load_json(STATE, []))
    token = get_access_token()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    for movie in movies:
        item_id = movie["archive_id"]
        # Publish only entries explicitly reviewed and approved by the site owner.
        if movie.get("rights_review") != "approved":
            print(f"SKIP {item_id}: rights_review is not approved")
            continue
        if item_id in posted:
            print(f"SKIP {item_id}: already posted")
            continue

        title = movie["title"]
        page_url = f"https://archive.org/details/{item_id}"
        video_url = movie.get("stream_url", "")
        download_url = movie.get("download_url", "")

        content = f"""
<p>{movie.get('description', 'Public-domain film information.')}</p>
<p><b>Rights / license:</b> {movie['license_name']}</p>
<p><b>Rights evidence:</b> <a href="{movie['rights_evidence_url']}">View license evidence</a></p>
<p><a href="{page_url}">Source record at Internet Archive</a></p>
{f'<h3>Watch</h3><p><a href="{video_url}">Stream movie</a></p>' if video_url else ''}
{f'<h3>Download</h3><p><a href="{download_url}">Download movie</a></p>' if download_url else ''}
<p><small>Nextplay publishes only titles reviewed for reuse rights. Check the source license and applicable law.</small></p>
"""
        payload = {"kind": "blogger#post", "title": title, "content": content}
        endpoint = f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/posts"
        params = {"isDraft": "false" if PUBLISH_LIVE else "true"}
        response = requests.post(endpoint, params=params, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        print(f"CREATED: {result.get('title')} | {result.get('url', 'Draft created')}")
        posted.add(item_id)

    STATE.write_text(json.dumps(sorted(posted), indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
