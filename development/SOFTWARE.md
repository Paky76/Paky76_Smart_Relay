# Ambiente di sviluppo (Windows 11)

## Installazione
- Arduino IDE 2.x o Arduino CLI, core ESP32 Espressif e profilo **XIAO_ESP32S3_PLUS** (vedi Seeed). Se il profilo Plus non compare aggiornare il core; non scegliere una scheda a caso.
- PubSubClient 2.8 (API MQTT impiegata dal firmware).
- Python 3.10+ per gateway e test, Docker Desktop con Compose per broker Mosquitto.
- KiCad 10 per la carrier; OpenSCAD per il case. Il generatore KiCad richiede pcbnew e NumPy come indicato nel sorgente.
- Git per versionamento; slicer della stampante per STL.
- Nessun account cloud o GPU richiesto per il relè.

Indice schede Arduino Espressif: https://espressif.github.io/arduino-esp32/package_esp32_index.json

## Compilazione di prova automatizzabile
Dalla root del repository in PowerShell:

```powershell
py -3 development\validate_project.py
py -3 -m unittest discover -s software/tests -v
py -3 development\build_firmware.py --install
```

L'opzione --install scarica core e libreria nell'ambiente Arduino locale; senza flag usa le dipendenze già installate.
Per ripetibilità registrare la versione del core stampata dalla CLI e usare --core-version VERSIONE durante l'installazione successiva.
Lo script individua il profilo Plus installato e compila una copia temporanea con credenziali dimostrative; non carica il firmware su hardware.
Se necessario specificare --fqbn con il valore esatto elencato da arduino-cli board listall XIAO.
Non è stato incluso un binario precompilato: la compilazione reale deve essere effettuata.

## Programmazione
Aprire software/firmware/Paky76SmartRelay/Paky76SmartRelay.ino in Arduino IDE.
Copiare config.example.h in config.h (ignorato da Git), impostare nome Wi-Fi,
host MQTT LAN, credenziali dispositivo e relay01. Con XIAO scollegato dalla carrier o con JP1 aperto, alimentatore e modulo relè scollegati, usare solo USB-C dati.
Selezionare XIAO_ESP32S3_PLUS e porta COM corretta; compilare e caricare.
Non condividere credenziali. Il firmware seleziona i GPIO dal target S3, e non va usato su un'altra scheda S3 con pinout differente.

## Gateway locale
Seguire [software/README](../software/README.md) per broker, ACL, configurazioni locali e START_GATEWAY.bat.
L'ESP32 usa l'IP LAN del PC, non localhost.
Dashboard: http://127.0.0.1:8780. API autenticata con token locale.
JARVIS: integrare l'adattatore nel router dei comandi; il gateway non è stato applicato direttamente all'installazione HOLO LAB dell'utente.
MQTT non cifrato: limitare alla LAN privata fidata, non esporre porte su Internet.

## Verifiche
Il gateway non può verificare da solo la posizione fisica dei contatti. Effettuare il [collaudo](COLLAUDO.md) con tester. Il firmware non è un dispositivo di sicurezza funzionale.
