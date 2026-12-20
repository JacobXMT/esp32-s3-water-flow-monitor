# Måling af vandflow med ESP32-S3

Et ESP32-S3-board måler på vandet, der kommer fra vandværket til huset. Det registrerer, hvornår vandet
løber, hvor længe, og giver en alarm, når det løber for længe. Målingerne vises på en lille lokal
hjemmeside, som kan åbnes på en pc og en iPhone.

## Sådan begynder du

1. Hent mappen: tryk på den grønne knap "Code" øverst på siden på GitHub, og vælg "Download ZIP". Pak
   filen ud.
2. Åbn `docs/brugervejledning.html`. Den viser målet, de ni trin og det, du kan gøre i en chat.
3. Åbn `START-I-CHAT.md`, og kopiér hele teksten ind som første besked i en ny chat med en AI. Chatten
   spørger dig derefter om én ting ad gangen.

Status 2026-12-20: specifikationen og mappens opbygning er på plads. Der er ingen kode endnu.

| Sti | Indhold |
|---|---|
| `START-I-CHAT.md` | Indsættes som første besked i en chat uden adgang til mappen. |
| `specifikation/specifikation.md` | Jacobs ord, kravene K1 til K9 og forslaget til opbygning. |
| `specifikation/aabne-punkter.md` | De åbne og de afgjorte punkter. |
| `firmware/` | Koden til boardet. |
| `web/` | Hjemmesiden, som boardet viser. |
| `docs/brugervejledning.html` | Brugervejledningen: målet, de ni trin og det, man kan gøre i en chat. Filen henter intet fra internettet og kan åbnes på en telefon. |
| `docs/brugervejledning.kilde.html` | Kilden til brugervejledningen, med tegningerne som Mermaid-tekst. |
| `scripts/byg_brugervejledning.py` | Bygger brugervejledningen af kilden. |
| `docs/` | Biblioteker, ledninger og afgørelser fra chat. |

Wifi-navn og adgangskode står kun i `firmware/include/secrets.h`. Git springer den fil over.
