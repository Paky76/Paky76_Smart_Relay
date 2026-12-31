# PAKY76 Smart Relay — Rev 1.3
## Seeed XIAO ESP32-S3 Plus

Centralina IoT a quattro canali per JARVIS / HOLO LAB, controllo locale Wi-Fi e MQTT.

![PCB XIAO ESP32-S3 Plus Rev 1.3](docs/PCB_3D_XIAO_Rev1.3.png)

*Render KiCad della carrier Rev 1.3 nuda: serigrafia XIAO S3+, due socket da 7 pin, quattro driver a transistor.*

> **Prototipo esclusivamente a 5 V DC / SELV. Non collegare alla rete 230 V.** Non è un dispositivo certificato. Verificare meccanica, firmware e funzionamento su hardware reale prima dell'utilizzo.

## Kit di sviluppo completo

[**Apri il kit di sviluppo**](development/README.md) — inventario acquisti (32 voci), cablaggio, montaggio, strumenti, configurazione Arduino, checklist di collaudo, fonti e script.

- [Distinta materiali con quantità](development/MATERIALI.md) · [CSV per Excel](development/Materiali_Rev1.3.csv)
- [Cablaggio](development/CABLAGGIO.md) · [Assemblaggio](development/ASSEMBLAGGIO.md) · [Collaudo](development/COLLAUDO.md)
- [Ambiente software](development/SOFTWARE.md) · [Verifiche](development/VALIDAZIONE.md)

## File della versione attuale (XIAO ESP32-S3 Plus)

| Risorsa | Collegamento |
|---|---|
| Manuale e pinout | [Rev 1.3 XIAO](variants/xiao-s3-plus/README.md) |
| PCB e schema KiCad | [Hardware Rev 1.3](variants/xiao-s3-plus/hardware/) |
| Gerber e forature | [Gerber ZIP Rev 1.3](variants/xiao-s3-plus/manufacturing/Paky76_Smart_Relay_XIAO_Rev1.3_Gerber.zip) |
| Distinta componenti | [BOM Rev 1.3](variants/xiao-s3-plus/hardware/BOM_assemblaggio.csv) |
| Schema PDF | [Schema Rev 1.3](variants/xiao-s3-plus/docs/Schema.pdf) |
| Verifiche elettriche | [Report Rev 1.3](variants/xiao-s3-plus/docs/Validation.txt) |
| Firmware Arduino | [Sketch comune](software/firmware/Paky76SmartRelay/) |
| Gateway, MQTT, dashboard JARVIS | [Software](software/) |
| Case modulare, STL e dime | [Contenitore Rev 1.2](enclosure/) |

## Caratteristiche

- Seeed XIAO ESP32-S3 Plus, alimentatore esterno certificato 5 V / 2 A.
- Carrier 66,04 × 50,80 mm, due strati, driver NPN a collettore aperto.
- Modulo relè CW-022 esterno, quattro ingressi active LOW.
- MQTT autenticato sulla LAN privata, dashboard e comandi locali JARVIS.
- Contenitore 164 × 90 × 37,8 mm nominali; riuso del case Rev 1.2 con verifica meccanica di USB, antenna e altezza socket.

| Canale | Pin XIAO | GPIO |
|---|---|---|
| 1 | D0 | 1 |
| 2 | D1 | 2 |
| 3 | D3 | 4 |
| 4 | D4 | 5 |

## Come iniziare

1. Consultare il [manuale Rev 1.3](variants/xiao-s3-plus/README.md) e verificare pinout del modulo relè e XIAO.
2. Configurare il [firmware e gateway](software/README.md), senza pubblicare credenziali.
3. Stampare prima le dime del [contenitore](enclosure/LEGGIMI.md) e verificare ingombri, USB, antenna e cablaggio.
4. Collaudare esclusivamente a 5 V DC; non usare il progetto per la rete elettrica.

## Stato delle verifiche

- KiCad 10.0.8: ERC, DRC e parità schema/PCB senza violazioni con le regole configurate; zero connessioni mancanti, 58 pin verificati.
- Gateway: cinque test unitari superati. Firmware da compilare e collaudare sullo XIAO.
- Case: sette STL originali, verifiche geometriche nominali superate per la Rev 1.2; compatibilità fisica Rev 1.3 da confermare.
- Nessun collaudo fisico, nessuna approvazione PCBA o certificazione del prodotto.

## Revisioni precedenti (archivio)

La Rev 1.1 per C3 non è compatibile con XIAO. Le cartelle originali hardware e manufacturing alla radice e i report C3 sono mantenuti per tracciabilità e **non vanno usati per fabbricare la variante XIAO**.

[Indice documentazione e archivio C3](docs/README.md).
