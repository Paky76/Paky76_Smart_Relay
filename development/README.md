# Kit di sviluppo — PAKY76 Smart Relay Rev 1.3

Versione corrente: Seeed XIAO ESP32-S3 Plus + carrier Rev 1.3 + modulo relè CW-022.
Il modulo XIAO si inserisce nei due socket laterali 1x7; i pad BAT+/BAT- e i pad inferiori rimangono liberi.

## Decisioni di progetto
- Il modulo blu delle foto è identificato dalla serigrafia CW-022 e dai quattro relè SRD-05VDC-SL-C; verificare il proprio esemplare e il comportamento degli ingressi.
- La scheda dimostrativa nelle foto usa un alimentatore AC/DC Hi-Link. Non fa parte di questo progetto: utilizziamo un alimentatore esterno isolato/certificato 5 V DC 2 A. Non montare componenti o cablare tensione di rete 230 V.
- Il modulo relè si acquista già assemblato; i quattro transistor sulla carrier pilotano gli ingressi del modulo, non direttamente le bobine.
- Non presumere che i contatti siano idonei a una data potenza sulla base della marcatura dei relè: il prototipo e il contenitore non sono certificati. Usare carichi dimostrativi 5 V DC a corrente limitata.
- Nessun componente va saldato sotto il XIAO; nessun collegamento batteria.

## Indice operativo
| Documento | Utilizzo |
|---|---|
| [Materiali](MATERIALI.md) e [inventario CSV](Materiali_Rev1.3.csv) | Acquisto e verifica di ogni parte |
| [Cablaggio](CABLAGGIO.md) | Pin, orientamento, alimentazione e segnali |
| [Assemblaggio](ASSEMBLAGGIO.md) | Ordine di montaggio e verifiche |
| [Software](SOFTWARE.md) | Arduino IDE/CLI, compilazione, upload e gateway Windows/JARVIS |
| [Collaudo](COLLAUDO.md) | Checklist e registrazione misure |
| [Fonti](FONTI.md) | Datasheet e documentazione originale |
| [validate_project.py](validate_project.py) | Controlli automatici offline (Python 3) |
| [build_firmware.py](build_firmware.py) | Compilazione Arduino CLI con configurazione di prova temporanea |
| [File_Manifest.txt](File_Manifest.txt) | SHA256 dei file critici di fabbricazione, firmware e stampa |
| [Rapporto verifiche](VALIDAZIONE.md) | Risultati realmente ottenuti e limiti |

## Sequenza
1. Confermare inventario, pinout, dimensioni del modulo relè e posizione fori.
2. Ordinare soltanto la carrier Rev 1.3 nuda dopo la verifica dimensionale.
3. Preparare firmware e gateway, con credenziali locali non committate.
4. Assemblare la carrier ed eseguire controlli elettrici prima di inserire XIAO.
5. Collaudare a 5 V tutti i canali, reset e perdita rete.
6. Stampare la dima e il case, verificare antenna e passaggio cavi, completare il collaudo.

Ogni fase ha un criterio di esito nel documento COLLAUDO. Non dichiarare pronto per produzione prima della validazione fisica.
