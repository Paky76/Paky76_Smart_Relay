#!/usr/bin/env python3
"""Compile a disposable copy using example config, never actual credentials."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKETCH = ROOT / "software/firmware/Paky76SmartRelay"
INDEX = "https://espressif.github.io/arduino-esp32/package_esp32_index.json"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", action="store_true", help="Download core and PubSubClient using Arduino CLI")
    parser.add_argument("--core-version", help="Optional explicit Espressif core version for reproducibility")
    parser.add_argument("--fqbn", help="Override with verified XIAO ESP32-S3 Plus board FQBN")
    options = parser.parse_args()
    cli = shutil.which("arduino-cli")
    if not cli:
        parser.exit(2, "Install Arduino CLI and add it to PATH (see SOFTWARE.md).\n")
    def run(*args, **kwargs):
        return subprocess.run([cli, *args], check=True, **kwargs)
    if options.install:
        run("core", "update-index", "--additional-urls", INDEX)
        core = "esp32:esp32" + ("@" + options.core_version if options.core_version else "")
        run("core", "install", core, "--additional-urls", INDEX)
        run("lib", "install", "PubSubClient@2.8")
    boards = json.loads(run("board", "listall", "--json", capture_output=True, text=True).stdout)
    matches = boards.get("boards", [])
    def is_plus(b):
        label = (b.get("name", "") + " " + b.get("fqbn", "")).lower()
        return all(s in label for s in ("xiao", "esp32", "s3", "plus"))
    supported = [b["fqbn"] for b in matches if is_plus(b) and b.get("fqbn", "").startswith("esp32:esp32:")]
    if options.fqbn:
        if options.fqbn not in supported:
            parser.exit(2, "FQBN non riconosciuto come profilo XIAO ESP32-S3 Plus installato.\n")
        fqbn = options.fqbn
    elif len(supported) == 1:
        fqbn = supported[0]
    else:
        parser.exit(2, f"Individuare il profilo XIAO ESP32-S3 Plus con arduino-cli board listall XIAO. Trovati: {supported}\n")
    with tempfile.TemporaryDirectory(prefix="paky76-build-") as directory:
        target = Path(directory) / SKETCH.name
        target.mkdir()
        shutil.copy2(SKETCH / "Paky76SmartRelay.ino", target / "Paky76SmartRelay.ino")
        shutil.copy2(SKETCH / "config.example.h", target / "config.h")
        print(f"Compilazione di prova: {fqbn}", flush=True)
        run("core", "list")
        run("lib", "list")
        run("compile", "--fqbn", fqbn, str(target))
    print("Compilazione di prova riuscita. Non sono stati prodotti binari per upload né programmate schede.")

if __name__ == "__main__":
    main()
