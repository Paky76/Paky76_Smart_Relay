"""Pure validation and exact, allow-listed Italian commands."""
import re
import unicodedata

CHANNELS = {1: "luce soggiorno", 2: "luce camera", 3: "ventilazione", 4: "dispositivo aux"}
ALIASES = {
    "la luce del soggiorno": 1, "luce soggiorno": 1,
    "la luce della camera": 2, "luce camera": 2,
    "la ventilazione": 3, "ventilazione": 3,
    "il dispositivo aux": 4, "dispositivo aux": 4,
    "tutto": 0, "tutti i dispositivi": 0,
}
def validate_command(channel, on):
    if type(channel) is not int or channel not in range(5) or type(on) is not bool:
        raise ValueError("channel deve essere 0-4, on deve essere booleano")
    return f"{channel}:{int(on)}"

def parse_voice(text):
    if not isinstance(text, str) or len(text) > 160:
        raise ValueError("Comando non valido")
    t = unicodedata.normalize("NFKC", text).casefold().strip().rstrip(".!?")
    t = re.sub(r"^jarvis[,\s]+", "", t)
    t = " ".join(t.split())
    m = re.fullmatch(r"(accendi|attiva|spegni|disattiva) (.+)", t)
    if not m or m[2] not in ALIASES:
        raise ValueError("Comando non riconosciuto: nessuna azione")
    return ALIASES[m[2]], m[1] in ("accendi", "attiva")

def decode_state(data):
    import json
    d = json.loads(data)
    if not isinstance(d, dict) or not re.fullmatch(r"[a-f0-9]{16}", str(d.get("session", ""))):
        raise ValueError("Sessione non valida")
    if type(d.get("mask")) is not int or not 0 <= d["mask"] <= 15:
        raise ValueError("Maschera non valida")
    return d["session"], d["mask"]
