# Åbne punkter til Jacob

Stilles ét ad gangen, i denne rækkefølge. Når et punkt er afgjort, flyttes det til "Afgjort" med hans
ord og datoen, og `specifikation.md` opdateres.

## Åbne

1. **Flowmåleren.** Hvad står der på den (tekst, tal, mærke)? Hvor mange ledninger har den, og hvilke
   farver? Et foto er nok. Hvis den er en del af vandværkets vandmåler, må den ikke åbnes eller ændres.
2. **Boardet.** Hvad står der på ESP32-S3-boardet (navn eller påskrift)? Et foto er nok.
3. **Grænsen for alarmen.** Hvor mange minutter må vandet løbe i træk, før det er en alarm?
4. **Mailen.** Hvilken mailadresse skal advarslen sendes til? Og hvilken mailkonto skal boardet sende
   fra? Sessionen anbefaler en ny konto, der kun bruges til dette, så hans egen adgangskode aldrig
   ligger på boardet.
5. **Historik.** Hvor længe skal perioderne gemmes: kun de seneste, eller over måneder? Skal de overleve,
   at boardet mister strømmen?
6. **Udviklingsværktøj.** Sessionen anbefaler PlatformIO med Arduino-rammen: mest udbredt til den slags
   målere og let at dele. Er det i orden?
7. **"The instruction set from this one".** Hvad skal med fra hans andet repository? Intet kopieres, før
   han har svaret.
8. **Navnet.** Er `esp32-s3-water-flow-monitor` i orden som navn på mappen og repositoriet?
9. **Publicering.** Hvornår skal repositoriet lægges på GitHub som offentligt?

## Afgjort

- **Overvågningen ligger på boardet, advarslen kommer som mail, og websiden vises af boardet.** Jacob,
  2026-12-20: "Ja." til sessionens spørgsmål "Vil du have overvågningen på boardet, advarslen på mail og
  websiden på boardet?"

- **Telefonen er en iPhone.** Jacob, 2026-12-20: "En iPhone."
- **Hjemmesiden er lokal til at begynde med.** Jacob, 2026-12-20: "Bare noget lokalt."
- **Alarm, når vandet løber for længe.** Jacob, 2026-12-20: "indbygge alarmer for, hvornår den kører for
  lang tid".
- **Sproget er dansk.** Jacob, 2026-12-20: "let's switch to Danish now".
