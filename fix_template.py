"""Fix Anki card template: make Back also load VSCode CSS, use left-align."""
import urllib.request
import json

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

# Key fix: Back ALSO loads _vscodeAnkiPlugin.css
# Front: left-align + vscode css
front_template = (
    '<link rel="stylesheet" href="_vscodeAnkiPlugin.css" />'
    '<style>'
    '.card { text-align: left; margin: 0 auto; max-width: 100%; }'
    '</style>'
    '<div class="card">{{Front}}</div>'
)

back_template = (
    '<link rel="stylesheet" href="_vscodeAnkiPlugin.css" />'
    '{{FrontSide}}'
    '<hr id=answer>'
    '<style>'
    '.back-card { text-align: left; }'
    '</style>'
    '<div class="back-card">{{Back}}</div>'
)

model_update = {
    "name": "BasicWithHighlightVSCode",
    "templates": {
        "Card 1": {
            "Front": front_template,
            "Back": back_template,
        }
    }
}

print("Updating model template (Back now loads VSCode CSS too)...")
result = anki_req("updateModelTemplates", {"model": model_update})
print(f"Result: {json.dumps(result, indent=2)}")
print("Template updated!")