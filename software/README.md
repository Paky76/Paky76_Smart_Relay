# PAKY76 Smart Relay — software comune C3 / S3

Per XIAO ESP32-S3 Plus seguire il [manuale Rev 1.3](../variants/xiao-s3-plus/README.md) per collegamenti e selezione scheda. Le istruzioni di cablaggio C3 qui sotto sono solo per la variante originale.

Prototipo di nodo IoT locale a quattro canali per JARVIS / HOLO LAB.
**Solo banco a bassa tensione 5 V DC.** Non collegare 230 V né carichi di rete.
Il progetto non è un PCB certificato, non contiene Gerber e non è pronto per produzione.

## Architettura
```
PAKY76 vocale / JARVIS (Windows 11)
       | HTTP locale, token
       v
Gateway Python :8780 (127.0.0.1) ---- dashboard browser
       | MQTT autenticato / LAN privata
       v
Broker Mosquitto :1883
       | MQTT
       v
ESP32-C3 SuperMini -> driver open collector x4 -> scheda CW-022 5 V
```
Non richiede GPU né servizi cloud. Non modifica l'installazione di JARVIS esistente:
l'adattatore è il punto di integrazione da aggiungere al suo router di azioni.

## A. Materiale e cablaggio
- ESP32-C3 SuperMini (verificare la serigrafia della propria variante).
- Modulo relè a quattro canali 5 V, ad es. CW-022, da verificare **active LOW**.
- 4 transistor NPN 2N3904 o BC337; verificare il pinout del componente acquistato.
- 4 resistenze 2,2 kΩ, 4 resistenze 10 kΩ.
- Alimentatore esterno regolato, isolato e certificato 5 V / 2 A.
- Per le prove ai contatti: LED con resistenza e sorgente 5 V DC, oppure tester di continuità con contatti completamente scollegati.

Non usare la scheda Hi-Link a 230 V mostrata nella foto e non usare il suo connettore
a sei pin senza modifiche: i GPIO8 e GPIO9 della foto sono pin di boot.
Questa variante ha GPIO3,4,5,7 e usa un buffer esterno.
Non alimentare le bobine dal pin 3V3. Non applicare 5 V ai GPIO.

| Canale | GPIO | Driver | Ingresso relè |
|---|---:|---|---|
| 1 | GPIO3 | NPN Q1 | IN1 |
| 2 | GPIO4 | NPN Q2 | IN2 |
| 3 | GPIO5 | NPN Q3 | IN3 |
| 4 | GPIO7 | NPN Q4 | IN4 |

Ciascun canale (ripetere quattro volte):
```
GPIO --- 2,2k ---+--- base NPN
                 |
                 10k
                 |
GND -------------+--- emettitore NPN
                      collettore NPN --- INx della scheda relè
```
GPIO HIGH = NPN conduce, INx LOW, relè attivo. GPIO LOW o alta impedenza =
NPN interdetto, INx deve essere inattivo grazie al pull-up del modulo.
Il circuito è adatto solo a ingressi active LOW che risultino OFF quando aperti.
Se il modulo non rispetta questo comportamento, non utilizzarlo con questo firmware.
L'interfaccia impedisce il collegamento diretto dell'ingresso a 5 V al GPIO.
Massa comune tra alimentatore, ESP32, driver e modulo relè. Jumper JD-VCC/VCC
mantenuto solo se la scheda conferma la configurazione di alimentazione comune a 5 V.
Non si ottiene isolamento galvanico tra ESP32 e modulo con questa configurazione.

Collegare +5 V dell'alimentatore in parallelo a VCC/JD-VCC del modulo (secondo il suo
schema) e al pin di ingresso 5V dell'ESP32 solo dopo aver verificato il pinout reale.
Per programmare via USB, scollegare l'alimentatore esterno e il modulo; non alimentare
contemporaneamente via USB e pin 5V a meno che lo schema della scheda lo consenta.
Non improvvisare collegamenti al positivo USB.

I morsetti del relè sono contatti separati COM/NO/NC; non forniscono alimentazione.
Per test di continuità usare COM e NO, così a relè inattivo il circuito è aperto.
Verificare la posizione esatta dalla serigrafia sul retro e dal tester.
Nessuna prova con rete elettrica. Non usare per serrature, riscaldamento, sistemi
di sicurezza o altri carichi critici; non è un dispositivo di sicurezza funzionale.

## B. Broker sul PC Windows 11
Docker Desktop deve essere disponibile (già usato nel tuo HOLO LAB).
Apri PowerShell nella cartella estratta. Scegli l'indirizzo IPv4 LAN del PC con ipconfig.
Non usare 127.0.0.1 come host MQTT dell'ESP32. PC ed ESP32 devono essere sulla stessa LAN.
Per il primo nodo lascia invariato il nome relay01.

1. Copia .env.example in .env e sostituisci MQTT_BIND_IP con l'IP LAN del PC.
2. Crea due password distinte e robuste nei prompt interattivi:

```powershell
Copy-Item .env.example .env
docker run --rm -it -v "${PWD}/broker:/mosquitto/config" eclipse-mosquitto:2 mosquitto_passwd -c /mosquitto/config/passwords paky_device
docker run --rm -it -v "${PWD}/broker:/mosquitto/config" eclipse-mosquitto:2 mosquitto_passwd /mosquitto/config/passwords paky_gateway
docker compose up -d
docker compose logs mqtt
```

Modifica il file .env prima dell'ultimo comando. Se Mosquitto non riesce a leggere
passwords, verifica autorizzazioni e condivisione del volume Docker.
Consentire la porta TCP 1883 nel firewall **solo sulla rete privata e per la
sottorete LAN fidata**. Non pubblicarla su Internet. MQTT in questa V1 non è cifrato:
per reti non fidate occorre TLS con autenticazione e configurazione aggiuntiva.
Il broker non consente utenti anonimi, ACL limitata al nodo relay01.
Per altri nodi aggiornare i nomi e le ACL; non riusare i client ID.

## C. Firmware
1. Arduino IDE: installare il core esp32 di Espressif e la libreria PubSubClient.
2. Selezionare XIAO_ESP32S3 (o la voce XIAO ESP32S3 del core installato) per XIAO ESP32-S3 Plus Rev 1.3; selezionare ESP32C3 Dev Module per SuperMini Rev 1.1/1.2. Il firmware sceglie i GPIO tramite il target del core. Non usare il profilo S3 con altri pinout.
3. Copiare firmware/Paky76SmartRelay/config.example.h in config.h nella stessa cartella.
4. Impostare Wi-Fi, host LAN e password paky_device, mantenere NODE_ID relay01.
5. Aprire Paky76SmartRelay.ino. Compilare e caricare con ESP32 da solo via USB.
6. Spegnere tutto prima di collegare il circuito di prova.

Il firmware inizializza i quattro pin LOW e imposta tutte le uscite OFF alla
perdita Wi-Fi/MQTT rilevata e a ogni riconnessione. Il keepalive è 10 secondi:
la rilevazione di un guasto di rete può richiedere diversi secondi, e non è
una garanzia di spegnimento istantaneo. Il driver e i pull-down sono necessari
anche durante boot/reset. Il gateway non ripristina automaticamente stati ON.

## D. Gateway e dashboard
Da PowerShell, genera un token casuale (non inserirlo nelle chat o nei log):
```powershell
py -3 -c "import secrets; print(secrets.token_urlsafe(32))"
Copy-Item gateway/config.example.json gateway/config.json
```
Imposta mqtt_host, password paky_gateway e api_token nel JSON.
Esegui START_GATEWAY.bat (crea la venv e installa paho-mqtt).
Apri http://127.0.0.1:8780 e inserisci il token.
Attendi che il nodo risulti online (heartbeat ogni circa 4 s).
Lo stato è quello comandato ai GPIO, non prova dell'effettivo stato dei contatti.

## E. JARVIS
Prova manuale dal PC:
```powershell
.venv\Scripts\python.exe gateway\jarvis_adapter.py "JARVIS, spegni tutto"
```
Comandi ammessi: accendi/spegni/attiva/disattiva + la luce del soggiorno,
la luce della camera, la ventilazione, il dispositivo aux, tutto.
Nessun comando fuzzy o testo arbitrario del modello è interpretato come azione.
Integrare gateway/jarvis_adapter.py nel router delle azioni di JARVIS chiamando
smart_relay(testo_trascritto) solo per intenzioni esplicite di controllo.
Per un comando ambiguo chiedere conferma. Non pronunciare "eseguito" sulla sola
risposta accepted: è invio al broker, non conferma fisica.
Per la conferma logica leggere GET /api/status e confrontare il bit richiesto
con lo stato fresco del nodo. Un sensore di feedback è necessario per una
conferma fisica. POST /api/relay accetta {"channel":1,"on":true}; 0 indica tutti.
POST /api/voice accetta {"text":"JARVIS, spegni tutto"}.
Le tre API richiedono Authorization: Bearer <token>. Il gateway ascolta solo in locale.

## F. Piano di collaudo
- [ ] Verificare modello del modulo, tensione bobine e trigger attivo LOW.
- [ ] Verificare che ogni IN aperto lasci il relè spento e non collegare IN direttamente al GPIO.
- [ ] Con alimentazione scollegata, verificare cablaggio, pinout transistor e assenza di corti.
- [ ] Alimentare solo a 5 V: tutti OFF al boot (anche a ESP32 scollegato).
- [ ] Verificare ciascun canale con tester o carico dimostrativo 5 V.
- [ ] Verificare tutti ON: tensione 5 V stabile, nessun reset, temperatura normale.
- [ ] Disconnettere Wi-Fi e broker separatamente: relè OFF quando rilevata perdita.
- [ ] Riconnettere: relè devono restare OFF, niente ripristino di vecchi comandi.
- [ ] Provare token errato, frase ambigua, canale non valido: nessuna azione.
- [ ] Verificare che i comandi e lo stato Dashboard corrispondano agli ingressi.
- [ ] Verificare adattatore JARVIS con il router reale.

## G. Limiti e verifiche
V1.0: sorgenti Arduino, gateway Python, dashboard, broker/ACL e test unitari.
Test Python: 5 gruppi di casi superati in ambiente di creazione; sintassi Python
e JavaScript controllata. Non compilato per ESP32, né verificato contro broker
reale, né collaudato su hardware. Il software è un prototipo, non un prodotto.
Non include integrazione applicata al codice JARVIS, schema PCB KiCad o Gerber.
Il progetto della foto usa un alimentatore da 600 mA e GPIO di bootstrap;
qui sono state scelte alimentazione esterna da 2 A e GPIO alternativi.
Documenti tecnici per verifica:
- ESP32-C3 Datasheet: https://documentation.espressif.com/esp32-c3_datasheet_en.pdf
- Songle SRD: https://techfun.cz/wp-content/uploads/2021/03/SRD-05VDC-SL-C-Datasheet.pdf
