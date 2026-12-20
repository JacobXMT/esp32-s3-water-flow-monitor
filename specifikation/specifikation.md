# Specifikation: måling af vandflow fra vandværket til huset, med ESP32-S3

Dette er projektets ene specifikation. Den opdateres på stedet, når Jacob afgør et åbent punkt.

## 1. Jacobs ord, ordret

Talt 2026-12-20, første gang (engelsk):

> "I'll have you create another repository for ESB programming on a chip called ESP S3 for controlling
> flow of electricity. Water flow. Giving outputs for websites. So that I can monitor the water flow in
> the house of my property. So I have the board, and I just need the code for implementation of this
> system, and of course I want to surveillance on my PC."

Talt 2026-12-20, anden gang (dansk). Teksten er talegenkendelse af en samtale; spørgsmål og svar står
blandet, som de blev optaget:

> "Jeg har ikke producentnavnet på flowmåler, eller ved, hvad den måler i. Men jeg vil gerne forklare dig
> formålet, således at du kan forberede mappen og indhold på en måde, så den kan overføres direkte til en
> chat, når jeg kommer hjem, hvor jeg ikke har adgang til Claude Code. Det vil være en stor hjælp, at du
> kan lave en infrastruktur i mappen, der understøtter lige præcis de specifikationer, jeg nu forklarer.
> Bare forklare generelt, hvad du vil. Prøv at forklare det. ESP'en skal måle på vand fra et vandværk til
> huset. Hvornår den kører, hvornår den ikke kører, hvor lang tid den kører. Og indbygge alarmer for,
> hvornår den kører for lang tid. Og det skal sendes til en hjemmeside, der kan kommunikere med en app
> til min telefon. Hvilken telefon har du? En iPhone. Hvilken hjemmeside er det? Det er jo meningen, det
> skulle være sådan en lille hjemmebygget, der kan kommunikere. Så den kan også bare ligge lokalt til
> starten? Det er præcis. Bare noget lokalt. Kan ved. Okay, så gem det som specifikationer og byg
> infrastrukturen. Og derefter stop og rapporter tilbage, at du er klar"

Talt 2026-12-20, tredje gang (dansk, talegenkendelse). Det er en overvejelse og et spørgsmål til
sessionen, ikke en afgørelse:

> "Vi har lige nogle yderligere specifikationer til systemets funktionalitet, fordi vi har diskuteret, at
> den kunne være på en app, som interaction interface for brugeren, som ejer vandbuller. Det kunne være
> en Streamlit-app. Hvad mener du er det bedste til sådan et formål? Fordi et krav er, at der skal kunne
> give en advarsel ved for langt forbrug. Og det kræver jo et timet overmålingssystem, som kan vurdere,
> om forbruget er højt eller lavt. Og dermed også sende en notifikation. Så der er tvivlsspørgsmålet
> også, hvilket interface til brugeren. En app på en telefon er komplekst, men uanset hvad, så kræver det
> egentlig bare en konstant overmåling, som kan måle, om niveauet er for højt eller for lavt, og vurdere
> det. Men notifikationen bør komme til brugeren, eventuelt gennem sms eller mail. Hvad mener du?"

## 2. Kravene, læst af hans ord

Hvert krav har et nummer, så en chat kan henvise til det. Ordene i parentes er hans.

| Nr. | Krav | Hans ord |
|---|---|---|
| K1 | ESP32-S3-boardet måler på vandet, der kommer fra vandværket til huset. | "ESP'en skal måle på vand fra et vandværk til huset" |
| K2 | Systemet registrerer, hvornår vandet løber, og hvornår det ikke løber. | "Hvornår den kører, hvornår den ikke kører" |
| K3 | Systemet registrerer, hvor længe vandet løber hver gang. | "hvor lang tid den kører" |
| K4 | Systemet giver en alarm, når vandet løber for længe. | "indbygge alarmer for, hvornår den kører for lang tid" |
| K5 | Målingerne sendes til en hjemmeside. Hjemmesiden er lille og hjemmebygget. | "sendes til en hjemmeside", "sådan en lille hjemmebygget" |
| K6 | Hjemmesiden ligger lokalt til at begynde med. | "Bare noget lokalt" |
| K7 | Hjemmesiden kan kommunikere med en app på hans telefon. Telefonen er en iPhone. | "kommunikere med en app til min telefon", "En iPhone" |
| K8 | Han kan følge med fra sin pc. | "I want to surveillance on my PC" |
| K10 | Overvågningen ligger på boardet selv og kører hele tiden. | "Ja." 2026-12-20, til sessionens spørgsmål |
| K11 | Advarslen sendes som mail. | "Ja." 2026-12-20, til sessionens spørgsmål |
| K12 | Det, ejeren ser, er en lille webside, som boardet selv viser. | "Ja." 2026-12-20, til sessionens spørgsmål |
| K9 | Mappen kan overføres direkte til en chat, hvor han ikke har Claude Code. | "overføres direkte til en chat" |

## 3. Det, der ikke er kendt

- Flowmålerens producent og type. Han har ikke navnet.
- Hvad flowmåleren måler i (for eksempel pulser pr. liter), og hvilket signal den giver.
- Hvilket ESP32-S3-board han præcist har.

Koden til at læse flowmåleren kan ikke skrives rigtigt, før de tre er kendt. Se `aabne-punkter.md`.

## 4. Opbygningen

Jacob sagde ja 2026-12-20 til dette spørgsmål fra sessionen: "Vil du have overvågningen på boardet,
advarslen på mail og websiden på boardet?" Punkt 3, 4 og 7 herunder er dermed hans afgørelse. Resten er
sessionens forslag.

1. **Måling.** Flowmåleren er forbundet til ét indgangsben på boardet. Boardet afgør hvert sekund, om
   vandet løber.
2. **Perioder.** Hver gang vandet begynder at løbe, starter en periode. Når det stopper, gemmes perioden
   med start, stop og varighed. Det dækker K2 og K3.
3. **Alarm.** Løber vandet længere end en grænse, sættes en alarm. Grænsen er et tal i opsætningen, som
   Jacob vælger. Overvågningen kører på boardet hele tiden, også når ingen har websiden åben. Det dækker
   K4 og K10.
4. **Hjemmeside.** Boardet er selv en lille webserver på hjemmets wifi. Siden viser: løber vandet nu,
   hvor længe, de seneste perioder, og om der er alarm. Der er ingen ekstra computer og ingen tjeneste
   udefra. Det dækker K5, K6, K8 og K12.
5. **iPhone.** Siden åbnes i Safari på hjemmets wifi og kan lægges på hjemmeskærmen, så den ser ud som
   en app. Det dækker K7 i første trin. En alarm, der selv dukker op på telefonen, kræver mere end en
   lokal side; den opgave løser mailen i punkt 7.
6. **Data til andre programmer.** Siden henter sine tal fra en adresse på boardet, der svarer med tal i
   JSON-format. En senere app kan hente de samme tal der.
7. **Mail ved alarm.** Når alarmen sættes, sender boardet selv en mail over husets wifi. Det kræver en
   mailkonto, som boardet sender fra. Kontoens adgangskode står kun i `firmware/include/secrets.h`. Det
   dækker K11.

Ikke med i første trin: sms (koster penge for hver besked), en rigtig app til telefonen, og Streamlit.
Streamlit med grafer over vandforbruget kan komme senere; det er ikke afgjort.

## 5. Det, der aldrig må ske

- Wifi-adgangskoder og nøgler må aldrig stå i en fil, der er i git. Repositoriet bliver offentligt.
  De står i `firmware/include/secrets.h`, som git springer over. Skabelonen er `secrets.example.h`.
- Intet publiceres på GitHub, før Jacob siger til.
- Ingen indgreb i husets vandinstallation foreslås uden at sige, at det kræver en autoriseret
  vvs-installatør. Systemet måler kun; det lukker ikke for vandet.
