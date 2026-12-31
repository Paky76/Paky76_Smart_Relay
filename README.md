# PAKY76 Smart Relay — Rev 1.3 (XIAO ESP32-S3 Plus)

Centralina IoT a quattro canali per JARVIS / HOLO LAB, con controllo locale Wi-Fi e MQTT, PCB carrier e contenitore modulare stampabile in 3D.

![Contenitore modulare](enclosure/docs/Anteprima_assemblata.jpg)

> **Prototipo esclusivamente a 5 V DC / SELV. Non collegare alla rete 230 V.** Non è un dispositivo certificato. PCB, firmware, meccanica e compatibilità di ogni modulo reale richiedono collaudo fisico.

## Nuova variante XIAO ESP32-S3 Plus

Per il modulo Seeed XIAO ESP32-S3 Plus utilizzare esclusivamente la [carrier Rev 1.3](variants/xiao-s3-plus/), con schema, PCB, BOM e Gerber separati. La carrier C3 Rev 1.1 è incompatibile elettricamente con lo XIAO. Il firmware comune seleziona la mappa GPIO in base al target di compilazione; gateway e MQTT invariati. Il case Rev 1.2 mantiene le quote della carrier, ma l'accesso USB, l'antenna esterna e l'altezza degli header richiedono prova fisica.

Le cartelle hardware e manufacturing alla radice e i report originali in docs restano lo storico per **ESP32-C3**; docs/PCB_3D.png mostra invece la nuova Rev 1.3 XIAO. [Indice documentazione](docs/README.md). Non ordinare quei Gerber per lo XIAO.

## Struttura

| Cartella | Contenuto |
|---|---|
| [hardware](hardware/) | KiCad Rev 1.1: schema, PCB, progetto, netlist, BOM |
| [manufacturing](manufacturing/) | Gerber e forature per il PCB nudo, ZIP Gerber |
| [docs](docs/) | Report ERC/DRC, schema PDF, render PCB, manuale |
| [software](software/) | Firmware ESP32-C3 / XIAO ESP32-S3 Plus, gateway Python per JARVIS, Mosquitto, dashboard e test |
| [enclosure](enclosure/) | Sorgente OpenSCAD Rev 1.2, 7 STL, dime di verifica, manuale |

## Caratteristiche della variante originale C3

- ESP32-C3 SuperMini, alimentatore esterno certificato 5 V / 2 A.
- Carrier 66,04 × 50,80 mm, 2 layer, driver NPN a collettore aperto.
- Modulo relè CW-022 esterno, quattro ingressi active LOW.
- MQTT autenticato sulla LAN privata, dashboard e comandi locali JARVIS.
- Contenitore 164 × 90 × 37,8 mm senza piastrine/piedini/viti, con due comparti stampabili separatamente.

## Come iniziare con la variante originale C3

1. Leggi il [manuale elettrico](docs/Hardware_Rev1.1.md) e verifica il pinout del tuo SuperMini e modulo relè.
2. Configura [firmware e gateway](software/README.md) usando i file di configurazione di esempio (non committare credenziali).
3. Stampa le dime prima delle basi e verifica le misure del modulo relè. Consulta il [manuale del contenitore](enclosure/LEGGIMI.md).
4. Verifica fisicamente il montaggio e collauda esclusivamente a 5 V DC.

![Disposizione interna illustrativa](enclosure/docs/Anteprima_interna.jpg)

## Stato delle verifiche originali C3 / contenitore

- KiCad 10.0.8: ERC 0, DRC 0, connessioni mancanti 0 e parità schema/PCB 0 con le regole configurate. [Report](docs/Validation.txt).
- Gateway: cinque gruppi di test unitari superati; firmware ESP32 non ancora compilato né collaudato.
- OpenSCAD: 7 STL chiusi, nessun bordo non manifold, verifiche geometriche nominali senza interferenze. [Report](enclosure/docs/STL_validation.txt).
- Dimensioni del modulo relè nominali (55 × 75 mm): verificare il proprio esemplare. STL in formato binario compatto, in millimetri.
- Nessuna verifica su hardware fisico, nessuna approvazione PCBA o certificazione del prodotto.

## Revisioni

- **1.0** — Firmware e gateway di controllo locale.
- **1.1** — PCB e file di fabbricazione del prototipo.
- **1.2** — Contenitore modulare, dime e integrazione della documentazione.
- **1.3** — Variante XIAO ESP32-S3 Plus: nuova carrier, firmware dual-target e riuso nominale del contenitore.

## PCB XIAO ESP32-S3 Plus Rev 1.3

![PCB XIAO ESP32-S3 Plus Rev 1.3](docs/PCB_3D.png)

[Render storico ESP32-C3 Rev 1.1](docs/PCB_3D_C3_Rev1.1.png).
