# PAKY76 Smart Relay – PCB Rev 1.1

**Prototipo hardware per JARVIS / HOLO LAB, esclusivamente 5 V DC SELV.**
Non installare a 230 V. Non è un dispositivo certificato né un progetto da
ordinare in serie prima di verifica meccanica, assemblaggio e collaudo.

## Risultato
- PCB 66,04 × 50,80 mm, FR-4 2 layer, spessore nominale 1,6 mm,
  rame standard 1 oz suggerito, 4 fori NPTH Ø3,2 mm.
- Schema e progetto KiCad 10.0.8, 120 segmenti, 1 via.
- Tracce segnali 0,33 mm, alimentazione/massa 0,85 mm.
- DRC configurato con clearance minima 0,20 mm, pista minima 0,25 mm,
  distanza rame bordo 0,30 mm.
- ERC 0 errori e warning; DRC 0 violazioni; 0 pad non connessi;
  parità schema/PCB 0 differenze, con le regole e i controlli indicati nei report.
  I pin NC espliciti non sono piste mancanti.
- F1 PTC resettable 1,1 A nominali, C1 470 µF e C2 100 nF,
  jumper JP1 per isolamento positivo dell'ESP32 dalla linea 5 V.
- Il modulo ESP32 si innesta su due socket; il CW-022 rimane esterno,
  collegato con un cavetto a 6 pin. Non è garantita la sovrapposizione meccanica
  con ogni clone del CW-022.
- Nessun circuito di rete elettrica, nessun relè ad alta tensione integrato.
- I 4 driver sono NPN open collector, con 1 kΩ di base (modifica rispetto ai
  2,2 kΩ della precedente V1.0) e 10 kΩ di pull-down. Firmware invariato.

## File
- hardware/Paky76_Smart_Relay.kicad_pro: aprire con KiCad 10.
- hardware/Paky76_Smart_Relay.kicad_sch: schema editabile.
- hardware/Paky76_Smart_Relay.kicad_pcb: PCB editabile.
- hardware/generate.py: generatore documentato (richiede KiCad 10, pcbnew,
  NumPy e librerie standard nella configurazione Linux usata).
- hardware/BOM.csv, netmap.csv, schematic.net: riferimenti e netlist.
- hardware/BOM_assemblaggio.csv: distinta per selezione componenti, non BOM PCBA approvata.
- docs/Schema.pdf, PCB_3D_C3_Rev1.1.png: schema e render della scheda nuda.
- docs/ERC.txt, DRC.txt, Drill_report.txt: report effettivi KiCad.
- docs/Placement_reference.csv: posizioni di riferimento, non CPL PCBA validato.
- docs/Paky76_Smart_Relay.xml: IPC-2581 per consultazione.
- manufacturing/: Gerber e forature generati dal PCB.
- manufacturing/Paky76_Smart_Relay_Gerber_Rev1.1.zip: solo dati per fabbricazione del PCB nudo.
- software/: pacchetto software V1.0 riutilizzato (istruzioni hardware di questo
  README hanno precedenza sul cablaggio a fili descritto nel software V1.0).

## Collegamenti e montaggio
### J1 alimentazione
Pin 1 +5 V, pin 2 GND. L'alimentatore deve essere esterno, regolato, isolato,
certificato 5 V 2 A, con limitazione di corrente. Nessun circuito a 230 V.
F1 è una protezione PTC supplementare, non protegge da polarità invertita
né garantisce intervento per ogni corrente di corto (verificare curva al
variare della temperatura e limitazione dell'alimentatore). Controllare il
verso prima di alimentare; nessuna protezione attiva contro inversione.

### J2 / J3 socket ESP32-C3 SuperMini
Visti dall'alto, USB verso il testo USB e pin 1 dei due socket; antenna verso
ANT, sul bordo inferiore. Distanza tra file 15,24 mm; passo 2,54 mm.
Prima di saldare misurare il modulo reale con calibro e controllarne tutti i pin.
La posizione nominale non garantisce il fit delle varianti. L'area antenna alla
base del modulo è stata lasciata senza piste di rame nella zona terminale;
verificare prestazioni RF, distanza da metalli e corpo dell'eventuale contenitore.

| Pin | J2 lato sinistro | J3 lato destro |
|---:|---|---|
| 1 | ESP_5V | GPIO5 (CH3) |
| 2 | GND | GPIO6 NC |
| 3 | 3V3 NC | GPIO7 (CH4) |
| 4 | GPIO4 (CH2) | GPIO8 NC |
| 5 | GPIO3 (CH1) | GPIO9 NC |
| 6 | GPIO2 NC | GPIO10 NC |
| 7 | GPIO1 NC | GPIO20 NC |
| 8 | GPIO0 NC | GPIO21 NC |

JP1 chiuso per normale uso con alimentatore 5 V. Per programmare: togliere
alimentazione esterna, scollegare il modulo relè, aprire JP1 e usare la sola USB.
Non collegare USB contemporaneamente a una sorgente esterna.

### J4 – modulo relè CW-022
1 GND, 2 IN1, 3 IN2, 4 IN3, 5 IN4, 6 +5 V.
La foto mostra lo stesso ordine GND-IN1-IN2-IN3-IN4-VCC, tuttavia prima di
inserire il cavetto verificare serigrafia sul proprio modulo. Nessun connettore
polarizzato: non invertire. Jumper JD-VCC/VCC eventualmente presente sul
CW-022 va mantenuto soltanto se previsto per alimentazione comune a 5 V.
Il modulo deve essere active LOW e OFF a ingresso aperto.
Misurare la corrente di ingresso e verificarne la capacità di pilotaggio:
base stimata 2,4 mA, saturazione con corrente del proprio ingresso da provare.
Il 2N3904 non pilota direttamente le bobine. I driver e i diodi delle bobine
sono sul CW-022. Nessun isolamento galvanico tra i due moduli in questo uso.
I contatti del CW-022 sono esterni e vanno utilizzati solo per carichi di
collaudo a bassissima tensione. Nessuna istruzione o autorizzazione di uso a 230 V.

### Assemblaggio
Saldare inizialmente F1, resistori, Q1-Q4, condensatori, morsetto, jumper e
connettori. Q1-Q4 pin 1 E, 2 B, 3 C: usare la specifica onsemi o verificare
il datasheet del componente acquistato; passo footprint largo 2,54 mm.
C1 positivo sul pad quadrato. Controllare le saldature e cortocircuiti.
Non saldare direttamente il SuperMini sulla carrier. Usare socket femmina
e header maschi sul SuperMini, verificando orientamento e altezza.
Il render è del PCB nudo: non contiene modelli 3D del SuperMini o del CW-022.

## Collaudo PRIMA di ordinare una seconda revisione o installare
1. Verificare meccanicamente modulo, socket, pinout, cavo, connettori e BOM.
2. Misurare continuità fra le piste previste e assenza di corto fra +5/GND.
3. Alimentare PCB senza moduli con alimentazione da banco limitata in corrente:
   misurare V5, ESP_5V con JP1 aperto/chiuso come da schema.
4. Spegnere, inserire ESP32 verificando 5V/GND e orientamento. Programmare
   separatamente via USB seguendo le istruzioni nella cartella software.
5. Con alimentazione scollegata connettere CW-022 dopo aver misurato e
   verificato polarità e caratteristiche dei suoi ingressi.
6. Accendere: tutti i relè devono restare OFF durante reset/boot. Provare
   tutti gli ingressi con tester o LED/circuiti dimostrativi 5 V.
7. Attivare tutti i relè: verificare corrente complessiva, caduta su F1,
   tensione 5 V sufficiente, temperatura del PTC e stabilità del Wi-Fi.
8. Eseguire i test di perdita rete, riconnessione e comandi di JARVIS descritti
   nella cartella software. Il firmware non è stato compilato né testato su ESP32.
9. Confermare versione PCB, componenti effettivi e misure prima della fabbricazione.

## Produzione prototipale
Gerber pronti per import nel viewer di un fabbricante, non approvazione
per produzione/PCBA. Importare lo ZIP interno, verificare contorno 66,04 ×
50,80 mm, 2 strati rame, soldermask, serigrafia e fori PTH/NPTH.
Impostazioni suggerite: FR-4, 1,6 mm, rame 1 oz, finitura HASL lead-free,
soldermask verde (o a scelta). Ordinare eventualmente soltanto PCB nudi
dopo validazione del fit, BOM e revisione elettrica. Assemblaggio manuale.
Non forniti codici LCSC o un CPL PCBA approvato. Le posizioni sono
riferimento tecnico, non tradotte in un servizio di assemblaggio specifico.

## Fonti tecniche
- SuperMini pinout: https://www.th3dstudio.com/wp-content/uploads/2024/05/ESP32-C3-SuperMini-datasheet.pdf
- SuperMini dimensioni: https://protosupplies.com/product/esp32c3-supermini/
- Transistor E-B-C: https://www.onsemi.com/pdf/datasheet/2n3904-d.pdf
- ESP32-C3: https://documentation.espressif.com/esp32-c3_datasheet_en.pdf
- PTC serie 1812L: https://www.littelfuse.com/~/media/electronics/datasheets/resettable_ptcs/littelfuse_ptc_1812l_datasheet.pdf.pdf
