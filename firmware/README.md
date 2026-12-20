# Firmware: koden til ESP32-S3-boardet

Tom endnu. Koden skrives, når flowmåleren og boardet er kendt (åbent punkt 1 og 2 i
`specifikation/aabne-punkter.md`) og udviklingsværktøjet er afgjort (punkt 6).

Planlagte dele, efter forslaget i `specifikation/specifikation.md` afsnit 4:

| Del | Opgave | Krav |
|---|---|---|
| måling | læser flowmåleren og afgør, om vandet løber | K1, K2 |
| perioder | gemmer start, stop og varighed for hver gang vandet løber | K3 |
| alarm | sætter en alarm, når vandet løber længere end grænsen | K4 |
| webserver | viser hjemmesiden og svarer med tal i JSON-format | K5 til K8 |
| opsætning | grænsen for alarmen, benet til flowmåleren, pulser pr. liter | K1, K4 |

`include/secrets.example.h` er skabelonen til wifi-navn og adgangskode.
