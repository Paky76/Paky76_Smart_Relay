# Checklist e registro di collaudo Rev 1.3

Data: __________ Operatore: __________ PCB/lotto: __________ Versione firmware: __________

Tutti i test sono da fare esclusivamente a 5 V DC. I campi sono lasciati vuoti per registrare misure effettive, non risultati simulati.

| Verifica | Criterio | Misura / esito |
|---|---|---|
| Pinout e fit | XIAO 2x7, 5V/GND corretti, pad inferiori liberi | |
| Modulo relè | CW-022 reale; OFF con IN aperti, active LOW | |
| PCB senza moduli | Nessun corto 5V/GND; continuità conforme allo schema | |
| Alimentazione | Tensione stabile entro limiti dei moduli; nessun reset | |
| JP1 aperto | ESP_5V isolato da V5 | |
| Corrente a riposo | Misurata e compatibile con alimentatore/PTC | |
| Quattro ON | Misurare corrente totale, tensione, temperatura PTC e stabilità; interrompere se anomalo | |
| CH1 | D0/IN1 e contatto effettivo corrispondenti | |
| CH2 | D1/IN2 e contatto effettivo corrispondenti | |
| CH3 | D3/IN3 e contatto effettivo corrispondenti | |
| CH4 | D4/IN4 e contatto effettivo corrispondenti | |
| Avvio/reset | Tutti i relè OFF anche a GPIO alta impedenza | |
| Perdita Wi-Fi | OFF una volta rilevata; misurare tempo | |
| Perdita MQTT | OFF una volta rilevata; misurare tempo | |
| Riconnessione | Nessun ripristino automatico ON | |
| Dashboard | Stato logico corretto; confermare contatto con tester | |
| JARVIS | Comandi espliciti corretti; frase ambigua rifiutata | |
| Case | Fit, antenna, USB, ventilazione, cavi protetti | |

Esito: ☐ Non eseguito ☐ Da correggere ☐ Prototipo 5 V collaudato

L'assenza di violazioni ERC/DRC non sostituisce queste prove. Nessuna prova del prototipo consente di dichiararlo adatto alla rete 230 V.
