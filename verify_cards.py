import urllib.request
import json
import os

ANKICONNECT_URL = "http://localhost:8765"
OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_result.txt")

def write(*args):
    msg = " ".join(str(a) for a in args)
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def anki_request(action, params=None):
    payload = {"action": action, "version": 6}
    if params is not None:
        payload["params"] = params
    req = urllib.request.Request(
        ANKICONNECT_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    resp = json.loads(urllib.request.urlopen(req, timeout=10).read())
    if resp.get("error"):
        raise Exception(f"AnkiConnect Error: {resp['error']}")
    return resp.get("result")

# 清空旧结果
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("")

# 查询所有带 vscode 标签的卡片
note_ids = anki_request("findNotes", {"query": "tag:vscode"})
if not isinstance(note_ids, list):
    write(f"Unexpected findNotes result: {note_ids}")
    note_ids = []
write(f"Total vscode-tagged notes: {len(note_ids)}")

if note_ids:
    notes_info = anki_request("notesInfo", {"notes": note_ids})
    for i, note in enumerate(notes_info, 1):
        front = note.get("fields", {}).get("Front", {}).get("value", "")
        back = note.get("fields", {}).get("Back", {}).get("value", "")
        tags = note.get("tags", [])
        write(f"\n--- Card {i} (ID: {note.get('noteId', 'unknown')}) ---")
        write(f"  Front: {front[:100]}")
        write(f"  Back: {back[:100]}")
        write(f"  Tags: {tags}")
else:
    write("No cards found. Run sync_to_anki.py first.")