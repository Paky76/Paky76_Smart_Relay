# PAKY76 Smart Relay Rev 1.3 — XIAO ESP32-S3 Plus

Prototipo 5 V DC SELV, esclusivamente. Non collegare alla rete 230 V.
Carrier dedicata incompatibile con la piedinatura ESP32-C3 della Rev 1.1.
Il modulo relè è il CW-022 esterno con ingressi active LOW, OFF a ingresso aperto.

## Mappa verificata sulle tabelle Seeed

| Canale | Pin XIAO | GPIO | Driver | Ingresso |
|---|---|---|---|---|
| 1 | D0 | 1 | Q1 | IN1 |
| 2 | D1 | 2 | Q2 | IN2 |
| 3 | D3 | 4 | Q3 | IN3 |
| 4 | D4 | 5 | Q4 | IN4 |

GPIO3 (D2) è uno strapping pin S3: lasciato scollegato. Ogni GPIO pilota
la base del proprio 2N3904 attraverso 1 kΩ e pull-down 10 kΩ.
Non collegare IN a 5 V direttamente ai pin XIAO. Rispettare il pinout del
transistor. HIGH = ON logico; il transistor porta IN a LOW.
Il driver non alimenta direttamente le bobine.

### J2 e J3: vista dall'alto, USB verso il testo USB

Due socket femmina 1x7, passo 2,54 mm, interasse file 15,24 mm.
Verificare fisicamente prima di saldare, soprattutto la posizione 5V/GND.

| Pin | J2 lato sinistro | J3 lato destro |
|---|---|---|
| 1 | D0 / GPIO1 (CH1) | 5V (ESP_5V) |
| 2 | D1 / GPIO2 (CH2) | GND |
| 3 | D2 / GPIO3 (NC) | 3V3 (NC) |
| 4 | D3 / GPIO4 (CH3) | D10 / GPIO9 (NC) |
| 5 | D4 / GPIO5 (CH4) | D9 / GPIO8 (NC) |
| 6 | D5 / GPIO6 (NC) | D8 / GPIO7 (NC) |
| 7 | D6 / GPIO43 (NC) | D7 / GPIO44 (NC) |

NC significa non collegato sulla carrier. Pad aggiuntivi inferiori XIAO
non utilizzati; evitare contatto con superfici conduttive. Collegare
l'antenna Wi-Fi U.FL prevista dal proprio modulo, senza forzare il connettore.

## Alimentazione e collaudo
Alimentatore esterno isolato e certificato 5 V DC 2 A. Connettore J1 pin 1 +5V,
pin 2 GND. PTC F1 1,1 A nominale, protezione supplementare non garantita
per tutti i guasti; verificare assorbimento e temperatura con quattro relè ON.
JP1 collega V5 a ESP_5V: aprire JP1, scollegare alimentatore e relè prima
della programmazione USB. Non alimentare simultaneamente da USB e 5V esterni.
J4: GND, IN1, IN2, IN3, IN4, +5V. Verificare ordine e trigger del modulo.
Usare solo contatti e carichi dimostrativi 5 V. Consultare anche il
[manuale Rev 1.1](../../docs/Hardware_Rev1.1.md) per le precauzioni e le
prove, **non** per il pinout J2/J3.

## Firmware
Nel core Arduino ESP32 selezionare XIAO_ESP32S3_PLUS, copiare config.example.h
in config.h e configurare Wi-Fi/MQTT. Lo sketch comune
[firmware](../../software/firmware/Paky76SmartRelay/) seleziona i GPIO
1,2,4,5 su target ESP32-S3; sul target ESP32-C3 conserva 3,4,5,7.
Non è una mappa universale per qualunque scheda ESP32-S3.
Gateway, dashboard, MQTT e JARVIS invariati.
Compilazione per XIAO e collaudo fisico da effettuare.

## Meccanica
Carrier 66,04 x 50,80 mm, stessi fori M3, J1 e J4 della Rev 1.1.
XIAO nominale 21 x 17,8 x 5 mm senza header e cavi.
Il [case modulare Rev 1.2](../../enclosure/) resta invariato, riuso nominale:
verificare altezza socket, accesso USB a coperchio rimosso, plug U.FL,
antenna e percorso cavi. Stampare prima la dima controller esistente.
Nessuna verifica fisica o certificazione. Non ordinare in serie.

## Fonti
- Seeed: https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/
- Seeed datasheet: https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf
- Espressif: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html

## Render PCB Rev 1.3

![Carrier XIAO ESP32-S3 Plus, PCB nudo](docs/PCB_3D.png)

Render KiCad della PCB nuda, senza modelli 3D del modulo o dei componenti assemblati.

## File
- hardware/: progetto KiCad Rev 1.3, BOM e generatore.
- docs/: schema PDF e report ERC/DRC.
- manufacturing/: file per fabbricazione del PCB nudo, non approvazione PCBA.
