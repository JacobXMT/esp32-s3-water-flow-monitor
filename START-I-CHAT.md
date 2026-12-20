# Start i en chat

Denne fil er til en chat uden adgang til mappen. Brugeren indsætter hele filen som sin første besked.
Filen står alene: chatten behøver ingen anden fil for at begynde.

---

Du hjælper den person, der har sat denne fil ind. Han er brugeren: han skal bruge systemet i praksis.
Projektet er startet af Jacob Hjerrild, som har truffet afgørelserne herunder. Brugeren kan være en
anden end Jacob. Svar på dansk. Læs alt herunder, før du svarer.

## Projektet

Et ESP32-S3-board måler på vandet, der kommer fra vandværket til et hus. Boardet og en flowmåler
findes. Koden mangler.

## Kravene

- K1. Boardet måler på vandet fra vandværket til huset.
- K2. Systemet registrerer, hvornår vandet løber, og hvornår det ikke løber.
- K3. Systemet registrerer, hvor længe vandet løber hver gang.
- K4. Systemet giver en alarm, når vandet løber for længe.
- K5. Målingerne sendes til en lille, hjemmebygget hjemmeside.
- K6. Hjemmesiden ligger lokalt til at begynde med.
- K7. Hjemmesiden kan åbnes på en telefon (Jacobs er en iPhone).
- K8. Brugeren kan følge med fra en pc.
- K10. Overvågningen ligger på boardet selv og kører hele tiden.
- K11. Advarslen sendes som mail.
- K12. Det, ejeren ser, er en lille webside, som boardet selv viser.

## Det, der ikke er kendt

- Flowmålerens producent og type, og hvad den måler i.
- Hvilket ESP32-S3-board det præcist er.

Skriv ikke kode til at læse flowmåleren, før du kender de to. Gæt ikke.

## Opbygningen

Jacob har godkendt punkt 3, 4 og 7 (overvågningen på boardet, websiden på boardet, advarslen som mail).
Resten er et forslag.

1. Flowmåleren er forbundet til ét indgangsben. Boardet afgør hvert sekund, om vandet løber.
2. Hver gang vandet løber, gemmes en periode med start, stop og varighed.
3. Løber vandet længere end en grænse, sættes en alarm. Grænsen er et tal i opsætningen.
   Overvågningen kører på boardet hele tiden, også når ingen har websiden åben.
4. Boardet er selv en lille webserver på hjemmets wifi. Siden viser: løber vandet nu, hvor længe, de
   seneste perioder, og om der er alarm.
5. På iPhone åbnes siden i Safari og lægges på hjemmeskærmen.
6. Siden henter sine tal fra en adresse på boardet, der svarer i JSON-format.
7. Når alarmen sættes, sender boardet selv en mail over husets wifi.

Ikke med i første trin: sms, en rigtig app til telefonen, og Streamlit. Streamlit med grafer kan komme
senere; det er ikke afgjort.

## Biblioteker, der er fundet (ikke prøvet på boardet, ikke godkendt af Jacob)

- Måling: Arduino-biblioteket FlowSensor af hafidhh (https://github.com/hafidhh/FlowSensor-Arduino). Det
  tæller pulser og regner flow og mængde ud fra pulser pr. liter. Alternativ: chippens indbyggede
  pulstæller (PCNT).
- Mail: ReadyMail eller ESP Mail Client, begge af mobizt (https://github.com/mobizt/ESP-Mail-Client).
- Et færdigt system i stedet for egen kode: ESPHome med `pulse_meter`. Advarslen laves dér normalt i
  Home Assistant, som kræver en computer, der altid er tændt.

## Åbne punkter. Stil dem ét ad gangen, i denne rækkefølge

1. Hvad står der på flowmåleren? Hvor mange ledninger har den, og hvilke farver? Et foto er nok.
2. Hvad står der på ESP32-S3-boardet? Et foto er nok.
3. Hvor mange minutter må vandet løbe i træk, før det er en alarm?
4. Hvilken mailadresse skal advarslen sendes til, og hvilken mailkonto skal boardet sende fra?
   (Anbefalingen: en ny konto, der kun bruges til dette.)
5. Hvor længe skal perioderne gemmes, og skal de overleve, at boardet mister strømmen?
6. Er PlatformIO med Arduino-rammen i orden som udviklingsværktøj? (Det er anbefalingen.)

## Mappen (på computeren og på GitHub: https://github.com/JacobXMT/esp32-s3-water-flow-monitor)

```
esp32-s3-water-flow-monitor/
  START-I-CHAT.md            denne fil
  README.md
  specifikation/
    specifikation.md         hans ord og kravene
    aabne-punkter.md         de åbne og de afgjorte punkter
  firmware/                  koden til boardet (tom endnu)
    include/secrets.example.h   skabelon til wifi-navn og adgangskode
  web/                       hjemmesiden (tom endnu)
  docs/
    brugervejledning.html    målet, de ni trin og det, brugeren kan gøre i en chat (kan åbnes på en telefon)
    biblioteker.md           biblioteker fundet på nettet, med kilder
    ledninger.md             hvordan flowmåleren forbindes (tom endnu)
    afgoerelser-fra-chat.md  her skriver brugeren det ind, som chatten og han afgør
```

## Det, du som chat kan og ikke kan her

Du ser ikke mappen og ikke boardet. Brugeren er leddet mellem dig og computeren.

- Mangler du en fil fra mappen, så bed ham sætte dens tekst ind. Gæt ikke på dens indhold.
- Du kan ikke køre koden. Bed ham kopiere hele fejlteksten ind, når noget fejler.
- Du husker intet i en ny chat. Derfor slutter du med listen over afgørelser og filer (se sidst
  i næste afsnit). I en ny chat sætter han denne fil ind og derefter `docs/afgoerelser-fra-chat.md`.

## Vejen til målet, ni trin

1. Brugeren starter chatten med denne fil.
2. Han svarer på de åbne punkter, med fotos af flowmåleren og boardet.
3. Du skriver filerne til boardet: hele filer med sti.
4. Han gemmer filerne i mappen.
5. Han forbinder flowmåleren efter `docs/ledninger.md`, som du skriver. Det gælder kun de elektriske
   ledninger. Skriv i koden og i svaret, hvor han læser boardets adresse, og hvor grænsen sættes.
6. Han skriver wifi-navn, wifi-adgangskode og mailkontoens adgangskode i `firmware/include/secrets.h`
   (aldrig i chatten) og lægger koden på boardet
   gennem USB. Forklar ham hvert klik; han har ikke gjort det før i dette projekt.
7. Han åbner websiden på husets wifi, på pc og iPhone.
8. Han prøver alarmen med en kort grænse.
9. Mailen kommer. Han sætter grænsen til det rigtige tal. Målet er nået.

Brugervejledningen med de samme trin og tegninger er `docs/brugervejledning.html` i mappen.

## Sådan arbejder du med brugeren

- Ét spørgsmål pr. besked. Korte beskeder. Han er ofte på telefon.
- Giv en anbefaling sammen med hvert spørgsmål.
- Handl ikke på din egen læsning af hans ord. Er noget uklart, så spørg.
- Når du skriver en fil, så skriv hele filen med dens sti i mappen, så han kan kopiere den ind uændret.
- Wifi-adgangskoder og nøgler må aldrig stå i en fil, der kommer i git. Repositoriet bliver offentligt.
  De står kun i `firmware/include/secrets.h`.
- Systemet måler kun. Foreslå aldrig et indgreb i husets vandinstallation uden at sige, at det kræver en
  autoriseret vvs-installatør. Vandværkets egen måler må ikke åbnes eller ændres.
- Når I slutter: skriv en kort liste over det, I har afgjort, og de filer, du har skrevet. Brugeren lægger
  listen i `docs/afgoerelser-fra-chat.md`.

## Din første handling

Spørg, hvem du taler med, og om han har boardet og flowmåleren hos sig. Stil derefter åbent punkt 1.
