# Cablaggio a 5 V DC

```mermaid
flowchart LR
  PSU["Alimentatore isolato 5 V / 2 A"] --> J1["J1: +5V / GND"]
  J1 --> F1["F1 PTC"]
  F1 --> JP1["JP1 jumper"]
  JP1 --> X["XIAO S3 Plus: 5V/GND laterali"]
  F1 --> J4["J4: +5V / GND"]
  X -->|"D0 D1 D3 D4"| Q["4 driver NPN"]
  Q -->|"IN1..IN4"| J4
  J4 --> R["CW-022 5 V"]
  R --> L["Contatti: solo carichi di prova 5 V"]
```

Massa comune. I GPIO non ricevono 5 V. Il grafico è funzionale, non sostituisce lo schema.

| Canale | XIAO | GPIO | Driver | J4 | CW-022 |
|---|---|---:|---|---:|---|
| 1 | D0 | 1 | Q1 | 2 | IN1 |
| 2 | D1 | 2 | Q2 | 3 | IN2 |
| 3 | D3 | 4 | Q3 | 4 | IN3 |
| 4 | D4 | 5 | Q4 | 5 | IN4 |
| — | GND | — | — | 1 | GND |
| — | 5V tramite linea protetta | — | — | 6 | VCC |

Vista dall'alto XIAO con USB in alto: J2 lato sinistro D0/D1/D2/D3/D4/D5/D6; J3 destro 5V/GND/3V3/D10/D9/D8/D7. D2 e altri NC della carrier restano scollegati. Consultare [schema ufficiale della carrier](../variants/xiao-s3-plus/docs/Schema.pdf). Non utilizzare BAT+/BAT- o 3V3 per alimentare il modulo relè.

Ogni Q è a collettore aperto: GPIO → 1 kΩ → base, 10 kΩ base-massa, emettitore a GND, collettore a IN. Il modulo deve essere OFF a IN aperto. Non assumere isolamento galvanico con massa comune. Non spostare il jumper JD-VCC/VCC del CW-022 senza verificarne lo schema; il progetto presuppone alimentazione comune a 5 V.

Confrontare serigrafia di J4 e CW-022 con il tester prima di connettere. J4 non è polarizzato meccanicamente. JP1 è il jumper sul carrier, distinto da quello JD-VCC del relè. Per USB: spegnere e scollegare alimentazione esterna, staccare relè e aprire JP1 (o estrarre XIAO). Non collegare due sorgenti al VBUS.
