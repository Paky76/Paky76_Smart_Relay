"""Call smart_relay(text) from JARVIS's action router, only for explicit commands."""
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError
from logic import parse_voice

def smart_relay(text):
    parse_voice(text)  # Reject ambiguous/non-control text before network access.
    cfg = json.loads((Path(__file__).parent / "config.json").read_text(encoding="utf-8"))
    req = Request(f"http://127.0.0.1:{cfg['http_port']}/api/voice",
                  data=json.dumps({"text": text}).encode(),
                  headers={"Content-Type":"application/json","Authorization":"Bearer "+cfg["api_token"]})
    try:
        with urlopen(req, timeout=3) as r:
            return json.load(r)
    except URLError as exc:
        raise RuntimeError(f"Smart Relay non disponibile: {exc}") from exc

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        raise SystemExit('Uso: python jarvis_adapter.py "JARVIS, spegni tutto"')
    print(smart_relay(" ".join(sys.argv[1:])))
