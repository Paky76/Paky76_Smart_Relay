#!/usr/bin/env python3
"""Offline consistency checks for Rev 1.3. No network or hardware access."""
from pathlib import Path
import csv
import hashlib
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VARIANT = ROOT / "variants/xiao-s3-plus"
def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def main():
    hw = VARIANT / "hardware"
    with (hw / "netmap.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    nets = {(r["reference"], r["pin"]): r["net"] for r in rows}
    require(len(nets) == len(rows) == 58, "Netmap pin count mismatch")
    expected = {
        ("J2","1"):"GPIO1", ("J2","2"):"GPIO2", ("J2","3"):"NC",
        ("J2","4"):"GPIO4", ("J2","5"):"GPIO5",
        ("J3","1"):"ESP_5V", ("J3","2"):"GND", ("J3","3"):"NC",
        **{("J4",str(i+1)): n for i,n in enumerate(["GND","IN1","IN2","IN3","IN4","V5"])}
    }
    for k,v in expected.items():
        require(nets.get(k)==v, f"Wrong connector mapping {k}")
    for i,gpio in enumerate((1,2,4,5),1):
        for k,v in {(f"R{i}","1"):f"GPIO{gpio}",(f"R{i}","2"):f"B{i}",
                    (f"R{i+4}","1"):f"B{i}",(f"R{i+4}","2"):"GND",
                    (f"Q{i}","1"):"GND",(f"Q{i}","2"):f"B{i}",(f"Q{i}","3"):f"IN{i}"}.items():
            require(nets.get(k)==v,f"Wrong driver mapping {k}")
    xml = ET.parse(hw / "schematic.xml")
    actual = {(n.get("ref"),n.get("pin")): net.get("name") for net in xml.findall(".//nets/net") for n in net.findall("node")}
    for k,v in nets.items():
        a = actual.get(k)
        require((a is None or a.startswith("unconnected-")) if v=="NC" else a=="/"+v,f"Netlist mismatch {k}")
    print("PASS 58 netlist pins, power pins and 4 driver channels")
    sketch = (ROOT / "software/firmware/Paky76SmartRelay/Paky76SmartRelay.ino").read_text()
    require(bool(re.search(r"CONFIG_IDF_TARGET_ESP32S3\)\s*constexpr uint8_t PINS\[\] = \{1, 2, 4, 5\}",sketch)), "S3 firmware mapping")
    print("PASS firmware pin map (static, not compilation)")
    man = VARIANT / "manufacturing"
    archive = man / "Paky76_Smart_Relay_XIAO_Rev1.3_Gerber.zip"
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None,"Damaged Gerber archive")
        names = {p.name for p in man.iterdir() if p.suffix in {".gtl",".gbl",".gts",".gbs",".gto",".gbo",".gm1",".drl",".gbrjob"}}
        require(set(z.namelist()) == names and len(names)==10,"Gerber archive file set")
        for name in names:
            require(z.read(name)==(man / name).read_bytes(),f"Gerber mismatch {name}")
    print("PASS Gerber ZIP matches all 10 manufacturing files")
    with (ROOT / "development/Materiali_Rev1.3.csv").open(newline="",encoding="utf-8") as f:
        inventory = list(csv.DictReader(f,delimiter=";"))
    require(all(int(r["Quantita"])>0 and all(r.values()) for r in inventory),"Incomplete inventory")
    print(f"PASS {len(inventory)} inventory entries")
    for line in (ROOT / "development/File_Manifest.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        sha, path = line.split("  ",1)
        require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest()==sha, f"Manifest mismatch {path}")
    print("PASS SHA256 manifest")
    print("Hardware physical validation and actual firmware compilation remain pending.")

if __name__ == "__main__":
    main()
