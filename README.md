# PAKY76 Smart Relay
### Rev. 1.3 · XIAO ESP32-S3 Plus · JARVIS / HOLO LAB

Centralina modulare a quattro canali, progettata per il controllo locale di dispositivi dimostrativi tramite Wi-Fi, dashboard web e comandi vocali JARVIS. Il microcontrollore è estraibile, il modulo relè è separato e il contenitore può essere stampato in 3D.

![PAKY76 Smart Relay — contenitore modulare assemblato](enclosure/docs/XIAO_Rev1.3_Contenitore.jpg)

*Render del contenitore reale da STL Rev. 1.2, riutilizzato per la Rev. 1.3. Ingombro nominale 164 × 90 × 37,8 mm senza ponti inferiori, piedini e viti. Hardware e montaggio da collaudare.*

**[Sito ufficiale](https://paky76.github.io/Paky76_Smart_Relay/)** · **[Kit di sviluppo](development/README.md)** · **[Distinta materiali](development/MATERIALI.md)** · **[Gerber XIAO](variants/xiao-s3-plus/manufacturing/Paky76_Smart_Relay_XIAO_Rev1.3_Gerber.zip)** · **[Firmware](software/firmware/Paky76SmartRelay/)** · **[STL](enclosure/STL/)** · **[Collaudo](development/COLLAUDO.md)**

> **PROTOTIPO 5 V DC / SELV.** Utilizzare esclusivamente un alimentatore esterno isolato, regolato e certificato. Non cablare né collegare alla rete 230 V. Non è un dispositivo certificato, non è un prodotto pronto per installazione o produzione in serie.

---

## 1. Panoramica del sistema

Il PAKY76 Smart Relay separa il controllo elettronico dal modulo relè. La carrier distribuisce i 5 V, protegge e condiziona i segnali a 3,3 V e ospita lo XIAO. Il CW-022 riceve quattro comandi active LOW attraverso i driver a collettore aperto. Il gateway sul PC gestisce comandi, stato logico e dashboard; il firmware comunica via MQTT sulla LAN privata.

| Caratteristica | Specifica |
|---|---|
| Microcontrollore | Seeed XIAO ESP32-S3 Plus |
| CPU | Xtensa LX7 dual-core, fino a 240 MHz |
| Radio | Wi-Fi 2,4 GHz; Bluetooth LE disponibile sul modulo, non usato dal firmware attuale |
| Canali | 4 indipendenti, modulo CW-022 esterno 5 V active LOW |
| Alimentazione | 5 V DC / 2 A esterna; PTC 1,1 A nominale supplementare |
| Logica | GPIO 3,3 V e quattro stadi NPN 2N3904 |
| PCB carrier | 66,04 × 50,80 mm; FR-4, 2 layer, 1,6 mm nominale |
| Interfaccia XIAO | 2 socket femmina 1×7, passo 2,54 mm |
| Interfaccia relè | J4 a 6 pin, GND/IN1/IN2/IN3/IN4/+5V |
| Comunicazione | MQTT autenticato su LAN privata (porta 1883), HTTP locale (8780) |
| Controllo | Dashboard web, API REST e adattatore JARVIS |
| Case | Due vani modulari, 7 STL, PETG suggerito |
| Stato | Revisione digitale verificata; compilazione e collaudo fisico da effettuare |

## 2. Architettura e funzionamento

```mermaid
flowchart LR
    subgraph PC["PC / JARVIS"]
      V["Comandi vocali"] --> G["Gateway Python"]
      D["Dashboard locale"] <--> G
      G <-->|MQTT autenticato| B["Broker Mosquitto"]
    end
    B <-->|Wi-Fi LAN| X["XIAO ESP32-S3 Plus"]
    X --> Q["4 driver NPN"]
    Q --> R["CW-022 • 4 relè"]
    P["Alimentatore esterno 5 V"] --> X
    P --> R
    R --> L["Carichi dimostrativi 5 V"]
```

All'avvio il firmware comanda OFF per tutti i canali. Quando rileva la perdita di Wi-Fi/MQTT, porta le uscite OFF; alla riconnessione non ripristina automaticamente stati ON. Il ritardo di rilevazione non è nullo: non è un sistema di sicurezza funzionale. La dashboard indica lo stato comandato, non misura la posizione fisica dei contatti.

## 3. Elettronica Rev. 1.3

![Carrier KiCad Rev. 1.3 per XIAO ESP32-S3 Plus](docs/PCB_3D_XIAO_Rev1.3.png)

*Render KiCad della PCB nuda, con serigrafia XIAO S3+ e due socket da 7 pin. Non è una fotografia di un prototipo assemblato.*

### Pinout XIAO e uscita relè

| Canale | Pin XIAO | GPIO | Driver | J4 pin | CW-022 |
|---|---|---:|---|---:|---|
| 1 | D0 | 1 | Q1 | 2 | IN1 |
| 2 | D1 | 2 | Q2 | 3 | IN2 |
| 3 | D3 | 4 | Q3 | 4 | IN3 |
| 4 | D4 | 5 | Q4 | 5 | IN4 |
| — | GND | — | — | 1 | GND |
| — | 5V (linea protetta) | — | — | 6 | VCC |

D2/GPIO3 e i restanti pin non utilizzati sono NC sulla carrier. GPIO HIGH = NPN ON, ingresso relè LOW. Il modulo deve risultare OFF a ingresso aperto. Non collegare direttamente ingressi a 5 V ai GPIO.

### Alimentazione e montaggio

- J1: ingresso 5 V e GND; F1, C1 e C2 costituiscono la linea protetta e il disaccoppiamento.
- JP1: jumper rimovibile dell'alimentazione XIAO; per programmazione USB scollegare alimentatore e relè, aprire JP1 (o estrarre XIAO). Non usare contemporaneamente USB e alimentazione esterna.
- XIAO: alimentazione sui pin laterali 5V/GND; nessun filo da saldare sui pad inferiori BAT+/BAT−. Due header maschi laterali se non già montati.
- Relè: cavetto J4 verificato per ordine e polarità; modulo CW-022 con ingressi active LOW. Nessun circuito di rete sul carrier.

**[Schema elettrico PDF](variants/xiao-s3-plus/docs/Schema.pdf)** · **[Progetto KiCad](variants/xiao-s3-plus/hardware/)** · **[Cablaggio completo](development/CABLAGGIO.md)** · **[Rapporti ERC/DRC](variants/xiao-s3-plus/docs/Validation.txt)**

## 4. Contenitore 3D e disposizione interna

![Disposizione interna illustrativa con XIAO S3 Plus e modulo relè](enclosure/docs/XIAO_Rev1.3_Interno.jpg)

*Render da STL effettivi con volumi semplificati dei componenti XIAO e CW-022. Le dimensioni del relè, l'antenna, il cavo USB e l'altezza degli header vanno verificati sull'esemplare reale. Il render non è una validazione del fit.*

| Elemento | Ingombro nominale | Quantità |
|---|---|---:|
| Base controller | 86 × 90 × 35 mm | 1 |
| Base relè | 78 × 90 × 35 mm | 1 |
| Coperchio controller | 86 × 90 × 5 mm | 1 |
| Coperchio relè | 78 × 90 × 5 mm | 1 |
| Ponte inferiore | Collegamento removibile dei due vani | 2 |
| Dima controller | 66,04 × 50,80 mm | 1 prova |
| Dima relè | 55 × 75 mm nominali | 1 prova |

Le basi si stampano separatamente; con 100 × 100 mm di piatto verificare margine per brim e clip. Consigliato PETG, layer 0,20 mm e 3–4 perimetri. Non scalare il modello. Prima di stampare il case, verificare gli interassi usando le dime. Il coperchio si rimuove per la programmazione USB. Verificare anche ventilazione e fermacavi.

**[Scarica gli STL](enclosure/STL/)** · **[Sorgente OpenSCAD](enclosure/source/Smart_Relay_Enclosure.scad)** · **[Manuale stampa e ferramenta](enclosure/LEGGIMI.md)**

## 5. Materiali necessari

| Quantità | Componente | Riferimento |
|---:|---|---|
| 1 | XIAO ESP32-S3 Plus + antenna compatibile | U1, ANT1 |
| 1 | Modulo CW-022 con 4 relè SRD-05VDC-SL-C, 5 V | MOD1 |
| 1 | Alimentatore esterno isolato e certificato 5 V / 2 A | PSU1 |
| 1 | PCB nuda Rev. 1.3 | PCB1 |
| 2 | Socket femmina 1×7, passo 2,54 mm | J2 / J3 |
| 2 | Header maschi 1×7, se non inclusi sul XIAO | U1 |
| 4 | NPN 2N3904, pinout E-B-C da verificare | Q1–Q4 |
| 4 + 4 | Resistori 1 kΩ + 10 kΩ, 1/4 W | R1–R8 |
| 1 + 1 | Condensatori 470 µF ≥10 V + 100 nF | C1 / C2 |
| 1 | PTC ripristinabile 1812 1,1 A | F1 |
| 1 ciascuno | Morsetto 2 poli, header 1×6, header 1×2 e jumper | J1, J4, JP1 |
| 1 ciascuno | Cavo 6 poli, cavo 5 V, USB-C dati | W1, W2, USB1 |
| 1 set | Case, distanziali, viti, rondelle, piedini, fermacavi | Meccanica |
| 1 set | Multimetro, alimentatore da banco limitato, LED/resistenze di prova; utensili | Collaudo |

L'inventario completo ha 32 voci, con specifiche, stato e quantità per assemblaggio manuale. Non sono inclusi moduli AC/DC a 230 V, batterie o connettori inferiori. Non sono stati verificati prezzi e disponibilità né approvati codici PCBA dei componenti candidati.

**[Distinta materiali completa](development/MATERIALI.md)** · **[CSV per Excel](development/Materiali_Rev1.3.csv)** · **[BOM carrier](variants/xiao-s3-plus/hardware/BOM_assemblaggio.csv)**

## 6. Firmware, dashboard e JARVIS

### Ambiente
Arduino IDE 2.x o Arduino CLI, core ESP32 Espressif con profilo XIAO_ESP32S3_PLUS, PubSubClient 2.8, Python 3.10+ e Docker Desktop/Compose per Mosquitto. Il controllo locale non richiede GPU o servizi cloud.

### Primo avvio
1. [Prepara l'ambiente](development/SOFTWARE.md). Copia config.example.h in config.h e imposta Wi-Fi/host MQTT/credenziali locali; non committarle.
2. Compila lo sketch per XIAO_ESP32S3_PLUS. Programma con solo USB-C, senza alimentazione esterna o relè collegati.
3. [Configura broker MQTT, ACL e gateway](software/README.md). Usa l'IP LAN del PC, non localhost per il dispositivo ESP32. Avvia il gateway con software/START_GATEWAY.bat dopo la configurazione.
4. Apri **http://127.0.0.1:8780** sul PC e usa il token API locale. Verifica lo stato online prima di inviare comandi.
5. [Integra l'adattatore JARVIS](software/gateway/jarvis_adapter.py) nel router di azioni. Esempi: “JARVIS, accendi la luce del soggiorno”, “JARVIS, spegni tutto”. Non interpretare automaticamente una frase ambigua come azione.

| API (solo gateway locale) | Funzione |
|---|---|
| GET /api/status | Stato logico e disponibilità nodo |
| POST /api/relay | Comando esplicito canale 1–4 (0 = tutti) |
| POST /api/voice | Parsing di un comando vocale ammesso |

Le API richiedono un bearer token locale. MQTT non è cifrato: limitarlo alla LAN privata fidata con ACL e firewall, non esporre porte Internet. Il gateway non è stato integrato nell'installazione JARVIS reale dell'utente né collaudato sui relè fisici.

**[Firmware Arduino](software/firmware/Paky76SmartRelay/)** · **[Gateway e dashboard](software/gateway/)** · **[Configurazione passo passo](development/SOFTWARE.md)**

## 7. Produzione prototipale e file

| Risorsa | File della revisione corrente |
|---|---|
| Progetto PCB, schema, netlist, BOM | [Hardware KiCad Rev. 1.3](variants/xiao-s3-plus/hardware/) |
| File di fabbricazione | [ZIP Gerber Rev. 1.3](variants/xiao-s3-plus/manufacturing/Paky76_Smart_Relay_XIAO_Rev1.3_Gerber.zip) |
| Schema PDF ed esiti elettrici | [Documentazione tecnica Rev. 1.3](variants/xiao-s3-plus/docs/) |
| Kit di sviluppo completo | [development/](development/README.md) |
| Inventario acquisti | [32 voci CSV](development/Materiali_Rev1.3.csv) |
| Cablaggio e montaggio | [Collegamenti](development/CABLAGGIO.md) · [Assemblaggio](development/ASSEMBLAGGIO.md) |
| Firmware e gateway | [software/](software/) |
| Modelli 3D | [enclosure/STL/](enclosure/STL/) |
| Sorgenti meccanici e render | [enclosure/source/](enclosure/source/) |
| Fonti e documentazione | [Datasheet e riferimenti](development/FONTI.md) |
| Registro e checklist | [Collaudo](development/COLLAUDO.md) |

Per l'ordine del PCB nudo, usare **solo i Gerber XIAO Rev. 1.3** e confermare contorno, layer, fori, spessore e anteprima con il fabbricante. La BOM è per assemblaggio manuale, non un pacchetto PCBA approvato. Prima di ordinare verificare modulo, componenti effettivi e fit delle dime.

## 8. Verifiche e prossimi passi

| Controllo | Risultato effettivo |
|---|---|
| ERC / DRC KiCad Rev. 1.3 | 0 violazioni con le regole configurate |
| Collegamenti mancanti / parità schema-PCB | 0 / 0 |
| Confronto netlist | 58 pin coerenti |
| Gerber ZIP | 10 file confrontati con gli originali |
| Pin firmware | Mappa S3 verificata staticamente |
| Gateway | 5 test unitari superati |
| STL | 7 modelli Rev. 1.2, verifiche geometriche nominali superate |
| Compilazione firmware | Da eseguire su toolchain Arduino |
| Fit fisico e prova con 4 relè | Da eseguire |
| Certificazione e uso a 230 V | Non validato, fuori ambito |

Controlli offline ripetibili dalla root (Windows):

```powershell
py -3 development\validate_project.py
py -3 -m unittest discover -s software/tests -v
py -3 development\build_firmware.py --install
```

Il terzo comando richiede Arduino CLI e scarica le dipendenze; compila una copia temporanea con credenziali dimostrative, non carica hardware. La verifica effettiva non è ancora stata eseguita.

### Roadmap
- [x] Progettazione carrier e documentazione Rev. 1.3
- [x] Gerber, schema, BOM e distinta materiali
- [x] Sorgenti firmware / gateway, controllo pin e test unitari
- [x] Modelli meccanici, dime e render
- [ ] Compilazione Arduino e caricamento dello sketch
- [ ] Verifica esemplare CW-022, continuità, polarità e fit
- [ ] Collaudo a 5 V di ogni canale, avvio, reset, perdita rete e quattro relè ON
- [ ] Integrazione con JARVIS su PC e montaggio finale

[Rapporto completo delle verifiche](development/VALIDAZIONE.md) · [Checklist misure da compilare](development/COLLAUDO.md)

---

## 9. Storico revisioni

| Rev. | Evoluzione |
|---|---|
| 1.0 | Firmware, broker e gateway originali |
| 1.1 | Carrier ESP32-C3 SuperMini, prototipo 5 V |
| 1.2 | Involucro modulare stampabile e dime |
| 1.3 | Carrier XIAO ESP32-S3 Plus, firmware dual-target, documentazione e kit sviluppo |

La variante C3 è mantenuta esclusivamente come storico. Non è elettricamente compatibile con XIAO. Le cartelle originali hardware e manufacturing alla radice non vanno usate per fabbricare la variante corrente: usare i collegamenti Rev. 1.3 sopra. [Indice documentazione e archivio](docs/README.md).

**PAKY76 · JARVIS / HOLO LAB**
