"""Delete all vscode-tagged notes so we can re-sync with proper formatting."""
import urllib.request
import json
import sys

ANKICONNECT = "http://localhost:8765"

def anki_req(action, params=None):
    payload = {"action": action, "version": 6}
    if params is not None:
        payload["params"] = params
    req = urllib.request.Request(
        ANKICONNECT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    resp = json.loads(urllib.request.urlopen(req, timeout=10).read())
    if resp.get("error"):
        raise Exception(f"AnkiConnect Error: {resp['error']}")
    return resp.get("result")

note_ids = anki_req("findNotes", {"query": "tag:vscode"})
print(f"Found {len(note_ids)} notes with tag 'vscode'")

if note_ids:
    anki_req("deleteNotes", {"notes": note_ids})
    print(f"Deleted {len(note_ids)} notes. Ready for fresh sync.")
else:
    print("No notes to delete.")