# Distinta materiali completa

La [distinta CSV](Materiali_Rev1.3.csv) contiene quantità, riferimenti, specifiche e stato. Si apre in Excel con delimitatore punto e virgola. Non attribuisce codici LCSC o MPN approvati ai generici; la [BOM carrier](../variants/xiao-s3-plus/hardware/BOM_assemblaggio.csv) rimane il riferimento elettrico.

## Elementi principali
| Quantità | Elemento |
|---:|---|
| 1 | XIAO ESP32-S3 Plus (già in tuo possesso), antenna compatibile |
| 1 | CW-022 4 relè 5 V già assemblato, active LOW verificato |
| 1 | Alimentatore esterno 5 V DC / 2 A isolato, regolato e certificato |
| 1 | PCB carrier Rev 1.3 |
| 2 | Socket femmina 1x7, passo 2,54 mm |
| 2 | Header maschi 1x7 se assenti sul modulo |
| 4 | Transistor 2N3904 (E-B-C effettivo da verificare) |
| 4 + 4 | Resistori 1 kΩ + 10 kΩ, 1/4 W |
| 1 + 1 | Condensatori 470 µF ≥10 V + 100 nF |
| 1 | PTC 1812 1,1 A, 16 V (MPN candidato) |
| 1 ciascuno | Morsetto J1, header J4, header JP1, shunt JP1 |
| 1 ciascuno | Cavetto 6 poli, cavo 5 V, cavo USB-C dati |
| 1 set | Case, ferramenta e fermacavi, come da CSV |

Non servono quattro relè sciolti, alimentatore Hi-Link, batteria, pad BAT o connettore inferiore B2B. Le immagini mostrano un CW-022 con header GND/IN1/IN2/IN3/IN4/VCC e jumper JD-VCC/VCC: non assumere compatibilità con tutti i cloni. Verificare anche la corrente di ingresso, che lo stato aperto sia OFF e le dimensioni effettive prima dell'acquisto.

## Ordine PCB
Caricare soltanto [Gerber ZIP Rev 1.3](../variants/xiao-s3-plus/manufacturing/Paky76_Smart_Relay_XIAO_Rev1.3_Gerber.zip). Controllare dimensioni, layer, fori, spessore e anteprima sul portale. Non usare Gerber C3. Questa è una distinta per assemblaggio manuale, non un pacchetto PCBA certificato. Nessun prezzo o disponibilità inventato.
