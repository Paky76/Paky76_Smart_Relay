# Assemblaggio

1. Verificare carrier XIAO Rev 1.3 (non C3), confrontare socket 2x7 e dimensioni; sovrapporre dima stampata e misurare fori del CW-022.
2. Su PCB senza alimentazione montare F1, otto resistori, Q1-Q4, C1/C2, J1, J4, JP1 e socket. Controllare valori, polarità C1 e piedinatura reale E-B-C di ciascun Q. Fare attenzione a non creare ponti di stagno.
3. Verificare continuità conformemente alla netlist, assenza di corto tra 5 V/GND, orientamento dei connettori; ispezionare con lente.
4. Con XIAO e relè scollegati, usare alimentatore da banco limitato in corrente; verificare J1, V5 e JP1 aperto/chiuso. Disalimentare.
5. Se necessario, saldare sullo XIAO solo due header laterali maschi 1x7. Nessun filo o pin sotto il modulo. Programmare separatamente via USB, poi scollegare USB.
6. Installare XIAO sui socket con USB verso indicazione USB della carrier. Verificare che i pin 5V e GND coincidano. Montare antenna secondo istruzioni Seeed.
7. Collegare CW-022 con cavo J4 verificato, solo a dispositivo spento. Accendere e provare ogni canale con carichi dimostrativi 5 V; mai con rete elettrica.
8. Stampare dime controller e relè. Se compatibili, stampare le basi, i coperchi e i ponti. Verificare ingombri di antenna, USB, connettori e distanziali, altezza del XIAO montato e fermacavi.
9. Montare case, controllare che nessuna saldatura tocchi il fondo, che la ventilazione rimanga libera.
10. Completare il [registro di collaudo](COLLAUDO.md), inclusi quattro relè contemporaneamente, avvio/reset e perdita rete. Non lasciare il prototipo acceso incustodito.

I render del case originario sono illustrativi e non dimostrano il fit reale dello XIAO. Nessuna approvazione di installazione a 230 V.
