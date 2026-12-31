# PAKY76 Smart Relay – contenitore modulare Rev 1.2
Modello per la scheda carrier KiCad Rev 1.1 + relè esterni CW-022 5 V. La [variante XIAO Rev 1.3](../variants/xiao-s3-plus/) mantiene contorno, fori, J1 e J4; riuso nominale degli STL, da verificare fisicamente con USB, antenna U.FL e socket montati. Nessun STL nuovo necessario per la sola geometria della carrier.

**SOLO BASSISSIMA TENSIONE (SELV).** L'involucro stampato non è certificato
per tensioni di rete. Non installare il modulo né i suoi contatti a 230 V.
L'alimentatore utilizzato resta esterno e certificato.

## Anteprime aggiornate per XIAO Rev 1.3

![Contenitore assemblato](docs/XIAO_Rev1.3_Contenitore.jpg)

![Vista interna XIAO Rev 1.3](docs/XIAO_Rev1.3_Interno.jpg)

Le viste sono state renderizzate dagli STL invariati Rev 1.2 con
[source/render_xiao_rev13.py](source/render_xiao_rev13.py), utilizzando
volumi illustrativi del XIAO Plus e CW-022. Non costituiscono una verifica di
assemblaggio. Le immagini Anteprima_assemblata e Anteprima_interna originali
sono storiche, riferite alla presentazione Rev 1.2/C3.

## 1. Geometria e scelta progettuale
La centralina è composta da due comparti separati e due coperchi ventilati.
I due corpi vengono uniti meccanicamente con due piastrine inferiori
rimovibili; il cavo di controllo passa attraverso una coppia di aperture
allineate. Possono essere stampati e montati anche separatamente.

| Elemento | Ingombro (mm) |
|---|---|
| Base controller | 86 × 90 × 35 |
| Base relè | 78 × 90 × 35 |
| Coperchio controller | 86 × 90 × 5 (con labbro) |
| Coperchio relè | 78 × 90 × 5 (con labbro) |
| Involucro assemblato | 164 × 90 × 37,8 (senza piastrine/piedini/viti) |
| Con piastrine sotto | 164 × 90 × 40,6 (senza piedini/viti) |
| PCB carrier | 66,04 × 50,80, quattro fori Ø3,2 |
| PCB relè nominale | 55 × 75, asse lungo disposto lungo Y |
| Spessore parete | 2,4 |
| Fondo | 3,2 |
| Coperchio piano | 2,8 |
| Gioco radiale del labbro | 0,35 per lato |
| Dima controller | 66,04 × 50,80 × 1,2 |
| Dima relè | 55 × 75 × 1,2 |

La carrier ha un appoggio integrato di 5 mm. Il PCB relè usa quattro
distanziali in nylon da 6 mm e quattro asole longitudinali sul fondo.
Il disegno della carrier deriva dalla Rev 1.1 effettivamente creata in KiCad.
La scheda relè in foto non è stata misurata: **55 × 75 × 19,3 mm è un
riferimento nominale per moduli analoghi**, non una misura dell'esemplare.
L'interasse trasversale ipotizzato è 48 mm; quello longitudinale 68 mm.
Le asole longitudinali permettono di regolare i punti in Y, non in X.
Verificare l'interasse reale prima di stampare la base relè.

La disposizione proposta mantiene l'antenna del SuperMini lontana dai
relè e da strutture metalliche per quanto praticabile. Prestazioni RF
da collaudare. Nessuna schermatura o certificazione EMI.

## 2. File da importare nello slicer
In questo repository il progetto elettronico Rev 1.1 è disponibile nelle cartelle hardware, manufacturing e software alla radice, senza modifiche funzionali.
Tutti gli STL sono in millimetri, già orientati per la stampa: basi con
fondo sul piano, coperchi con faccia esterna sul piano e labbro verso l'alto.

| STL | Quantità | Funzione |
|---|---:|---|
| controller_base.stl | 1 | Vano carrier |
| controller_lid.stl | 1 | Coperchio inciso PAKY76 |
| relay_base.stl | 1 | Vano relè |
| relay_lid.stl | 1 | Coperchio inciso SMART RELAY |
| bridge.stl | 2 | Piastrine di unione inferiori |
| fit_controller.stl | 1 (prova) | Dima fori carrier |
| fit_relay.stl | 1 (prova) | Dima nominale del modulo relè |

**Ordine consigliato:** stampare le dime prima di tutto; poi le basi, i
coperchi e le piastrine. Se l'area della stampante è 100 × 100 mm, ciascun
pezzo principale rientra nominalmente, ma lasciare margine per brim,
clip del piatto e corsa reale della macchina. Se il piatto è più piccolo
di 90 × 86 mm, non scalare i modelli: si perderebbero gli interassi.

## 3. Parametri di stampa suggeriti
- Materiale PETG, preferibilmente per migliore resistenza termica e tenacità.
- Ugello 0,4 mm (se disponibile), layer 0,20 mm.
- 3–4 perimetri, 4–5 strati superiori/inferiori, infill 20–30%.
- Parametri di temperatura del produttore del filamento.
- Progetto orientato per stampa senza supporti estesi. Controllare nello
  slicer le piccole incisioni, le sedi vite e la qualità del primo strato.
- Facoltativo brim di 3–5 mm se compatibile con le dimensioni del piatto.
- Compensare l'elephant foot se necessario; non scalare gli interassi.
- Dima e prova vite prima della stampa lunga. Il foro pilota del coperchio
  è 2,65 mm, per vite da plastica M3 da provare sul materiale scelto.
  Non serrare eccessivamente; adattare diametro pilota/vite se necessario.

Non viene fornito un G-code: dipenderebbe dal modello di stampante,
dall'ugello e dal materiale. Il peso e il tempo vanno stimati nello slicer.

## 4. Ferramenta indicativa (da misurare e verificare)
- 8 viti da plastica tipo M3 × 8 mm per i coperchi (4 per vano).
- 4 bulloni M3 nylon × 12 mm, 4 rondelle e 4 dadi M3 nylon per fissare la
  carrier sui supporti integrati: controllare che le teste entrino nella
  lamatura Ø6,35 mm; accorciare o scegliere altra testa se necessario.
- 4 distanziali M3 femmina/femmina in nylon da 6 mm, 8 viti M3 nylon,
  rondelle ampie per le asole del modulo relè (lunghezza inferiore 6 mm
  circa, superiore 4–6 mm, secondo profondità del distanziale).
- 4 bulloni M3 × 10 mm e 4 dadi con rondelle per le due piastrine d'unione.
- 8 piedini adesivi in gomma alti almeno 5 mm quando si usano le piastrine
  inferiori: compensare lo spessore di piastrine e teste vite.
- Cavo 6 poli con connettori compatibili verificati; fermacavi o fascette
  isolanti da adattare al cablaggio.

La ferramenta non è inclusa nei modelli STL. Usare componenti non conduttivi
in prossimità delle PCB; non lasciare dadi o altre parti metalliche libere.

## 5. Montaggio e cablaggio, solo 5 V
1. Misurare entrambi i moduli e i fori con un calibro. Sovrapporre le dime
   all'hardware scollegato e verificare allineamento e ingombro.
2. Stampare i pezzi principali. Sbavare le aperture e controllare il labbro
   dei coperchi senza forzare.
3. Posizionare i bulloni della carrier dal fondo. Installare il PCB sopra
   le quattro colonnine, con il lato componenti rivolto verso il coperchio.
   Il connettore J1 deve stare verso l'apertura frontale (Y=0); J4 sul lato
   destro verso il vano relè. Usare rondelle e dadi isolanti.
4. Fissare i distanziali in nylon nelle asole del vano relè. Montare il
   CW-022 con la morsettiera dei contatti verso l'apertura esterna destra.
   Verificare che nessuna saldatura tocchi il fondo, che i distanziali non
   interferiscano con i pilastri e che il modulo stia a livello.
5. Affiancare le due basi (controller a sinistra). Montare le piastrine
   inferiori su Y=16 e Y=74, unire con viti e dadi, applicare i piedini.
6. Far passare il cavetto da J4 attraverso le aperture centrali da 23 mm.
   Controllare il verso GND/IN1/IN2/IN3/IN4/VCC sul modulo reale. Non
   alimentare se non si è verificata la corrispondenza dei connettori.
7. Collegare i cavi a bassissima tensione in ingresso e sui contatti
   esterni solo secondo il manuale elettrico della Rev 1.1. Le aperture
   nel contenitore non sono pressacavi: predisporre un fermacavo adatto
   al diametro usato e proteggere i cavi dallo sfregamento.
8. Per USB/programmazione scollegare alimentazione esterna e relè, aprire
   JP1, rimuovere il coperchio del controller. La finestra serve al passaggio
   dei cavi, non garantisce l'accesso diretto con ogni presa/plug USB-C.
9. Collaudare a coperchio aperto e con carichi dimostrativi 5 V. Controllare
   temperatura, caduta di tensione e stabilità del Wi-Fi con tutti i relè
   attivi. Disalimentare prima di scollegare o serrare i morsetti.
10. Solo dopo il collaudo, montare i coperchi. Non coprire le griglie.
    Non lasciare il prototipo in funzione incustodito; non è un dispositivo
    di sicurezza e non è progettato per carichi di rete.

## 6. Modifica parametrica con OpenSCAD
Aprire source/Smart_Relay_Enclosure.scad. Tutte le quote sono in millimetri.
Per il modulo reale misurare larghezza (X), lunghezza (Y) e interassi dei
fori; se il disegno dei fori è simmetrico impostare:
  relay_pcb_w = larghezza reale
  relay_pcb_d = lunghezza reale
  relay_hole_x = (larghezza - interasse X)/2
  relay_hole_y = (lunghezza - interasse Y)/2
Se i fori non sono simmetrici, modificare la funzione relay_holes() per
le quattro coordinate reali. Se un modulo è troppo grande, adeguare il
vano e rivalutare viti, asole e dimensioni piatto. Non modificare la
carrier se la Rev 1.1 è quella effettivamente fabbricata.
Selezionare part nel Customizer (controller_base/controller_lid/relay_base/
relay_lid/bridge/fit_controller/fit_relay), F6, esportare STL. I sorgenti
includono anche assembly e quattro modalità verify*.

Da PowerShell, nella cartella estratta, se OpenSCAD è installato e in PATH:
    .\source\export_stl.ps1
(se i criteri di PowerShell lo consentono; altrimenti esportare manualmente da OpenSCAD).

## 7. Verifiche e limiti
- Sette STL generati con OpenSCAD CGAL e analizzati: solidi chiusi, nessun
  bordo non manifold, volume positivo e quote coerenti.
- Verificata digitalmente l'assenza di intersezione volumetrica fra base
  e rispettivo coperchio, e fra base e rettangolo PCB alla quota prevista.
  Le prove geometriche usano una tolleranza verticale di 0,01 mm per
  evitare superfici di contatto coincidenti; non simulano parti reali.
- Non stampato né provato fisicamente. Non verificati ritiri, filettatura,
  tolleranza del proprio slicer, temperatura, fit dei cavi, prestazioni RF
  e del fermacavo. La meccanica del modulo relè è nominale da confermare.
- I render mostrano le superfici dei modelli STL; le PCB e i componenti
  del render aperto sono volumi illustrativi, non modelli 3D del produttore.
- Non sono stati modificati il PCB elettronico, firmware o gateway Rev 1.1.

Riferimento per le quote nominali del modulo relè analogo:
https://calcuttaelectronics.com/product/4-channel-relay-module-5v-with-optocoupler/
