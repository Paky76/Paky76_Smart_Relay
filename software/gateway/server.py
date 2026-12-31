"""Local HTTP/MQTT bridge. Run with Python 3.10+."""
import hmac
import json
import re
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import paho.mqtt.client as mqtt
from logic import validate_command, parse_voice, decode_state

ROOT = Path(__file__).resolve().parent
cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
if len(cfg["api_token"]) < 24 or cfg["api_token"].startswith("CHANGE") or cfg["mqtt_password"].startswith("CHANGE"):
    raise SystemExit("Impostare password MQTT e token API in config.json.")
if not re.fullmatch(r"[a-zA-Z0-9_-]{1,32}", cfg["node_id"]):
    raise SystemExit("node_id non valido")
BASE = "paky76/" + cfg["node_id"]
lock = threading.Lock()
state = dict(connected=False, online=False, session=None, mask=None, fresh=0.0)

def snapshot():
    with lock:
        ready = state["connected"] and state["online"] and time.monotonic() - state["fresh"] < 10 and state["session"] is not None
        return {"ready": bool(ready), "mask": state["mask"] if ready else None,
                "node": cfg["node_id"], "broker_connected": state["connected"]}

def on_connect(client, userdata, flags, reason, properties):
    with lock:
        state.update(connected=not reason.is_failure, online=False, session=None, mask=None, fresh=0.0)
    if not reason.is_failure:
        client.subscribe([(BASE + "/availability", 1), (BASE + "/state", 1)])

def on_disconnect(client, userdata, flags, reason, properties):
    with lock:
        state.update(connected=False, online=False, session=None, mask=None, fresh=0.0)

def on_message(client, userdata, msg):
    with lock:
        if msg.topic == BASE + "/availability":
            state["online"] = msg.payload == b"online"
            state["fresh"] = 0.0
        elif msg.topic == BASE + "/state":
            try:
                session, mask = decode_state(msg.payload)
            except (ValueError, TypeError):
                return
            state.update(session=session, mask=mask)
            if not msg.retain:
                state["fresh"] = time.monotonic()

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="paky-gw-" + secrets.token_hex(4))
client.username_pw_set(cfg["mqtt_user"], cfg["mqtt_password"])
client.on_connect = on_connect
client.on_disconnect = on_disconnect
client.on_message = on_message

def send(channel, on):
    payload = validate_command(channel, on)
    with lock:
        if not (state["connected"] and state["online"] and state["session"] and time.monotonic() - state["fresh"] < 10):
            raise RuntimeError("Nodo non raggiungibile o stato scaduto")
        # No retained commands. Session token changes at each ESP32 reconnect.
        info = client.publish(BASE + "/cmd/" + state["session"], payload, qos=0, retain=False)
        if info.rc != mqtt.MQTT_ERR_SUCCESS:
            raise RuntimeError("Invio non riuscito")
    return {"accepted": True, "confirmed": False, "message": "Inviato, attendere lo stato del nodo"}

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def authorized(self):
        token = self.headers.get("Authorization", "")
        return hmac.compare_digest(token.encode(), ("Bearer " + cfg["api_token"]).encode())
    def do_GET(self):
        if self.path == "/":
            body = (ROOT / "dashboard.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; frame-ancestors 'none'")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/status":
            self.reply(200, snapshot()) if self.authorized() else self.reply(401, {"error":"Token richiesto"})
        else:
            self.reply(404, {"error":"Non trovato"})
    def do_POST(self):
        if not self.authorized():
            self.reply(401, {"error":"Token richiesto"}); return
        if self.path not in ("/api/relay", "/api/voice"):
            self.reply(404, {"error":"Non trovato"}); return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 2048: raise ValueError("Corpo non valido")
            d = json.loads(self.rfile.read(size))
            if not isinstance(d, dict): raise ValueError("JSON non valido")
            ch, on = parse_voice(d.get("text")) if self.path == "/api/voice" else (d.get("channel"), d.get("on"))
            self.reply(202, send(ch, on))
        except (ValueError, TypeError) as e:
            self.reply(400, {"error":str(e)})
        except RuntimeError as e:
            self.reply(503, {"error":str(e)})

if __name__ == "__main__":
    client.connect_async(cfg["mqtt_host"], cfg["mqtt_port"], 15)
    client.loop_start()
    http = ThreadingHTTPServer(("127.0.0.1", cfg["http_port"]), Handler)
    print(f"PAKY76 Smart Relay: http://127.0.0.1:{cfg['http_port']}")
    try:
        http.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        http.server_close()
        client.disconnect()
        client.loop_stop()
