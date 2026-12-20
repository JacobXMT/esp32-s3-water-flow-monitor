# Biblioteker til koden på boardet

Søgt på nettet 2026-12-20 på Jacobs ordre: "Vi leder efter biblioteker, der er tilgængelige til koden på
sådan et board. Søg online." Fundene er læst fra søgeresultater. Ingen af bibliotekerne er prøvet på
boardet, og støtten for netop ESP32-S3 er ikke bekræftet for hvert af dem.

## Måling af vandflow

| Bibliotek | Hvad det gør | Kilde |
|---|---|---|
| FlowSensor (hafidhh) | Arduino-bibliotek til flowmålere, der giver pulser. Regner flow og mængde ud fra pulser pr. liter. Har færdige tal for YF-S201, YF-B1 og flere OF-typer. Mærket til ESP32 og ESP8266. Findes i Arduinos biblioteksstyring. | https://github.com/hafidhh/FlowSensor-Arduino |
| YFS201 (galihru) | Kun til flowmåleren YF-S201. Havde advarsler ved optagelsen i Arduinos register. | https://github.com/arduino/library-registry/pull/6015 |
| WaterFlow (Tobiyouth) | Flow og mængde. Støtte for ESP32 er ikke bekræftet. | https://reference.arduino.cc/reference/en/libraries/waterflow |
| PCNT, chippens indbyggede pulstæller | Tæller pulser i chippen selv, med filter mod støj. Hører til Espressifs egen software; intet ekstra bibliotek. | https://docs.espressif.com/projects/esp-idf/en/release-v5.4/api-reference/peripherals/pcnt.html |

Alle virker på samme måde: flowmåleren giver en puls for en bestemt mængde vand, og koden tæller pulser.
Derfor skal tallet "pulser pr. liter" for Jacobs flowmåler kendes, uanset bibliotek.

## Et færdigt system i stedet for egen kode: ESPHome

ESPHome er færdig software til ESP32-boards. Man skriver en opsætningsfil i stedet for kode. Dens
`pulse_meter` er lavet til vandmålere med få pulser. Advarslen "vandet løber for længe" laves dér
normalt i Home Assistant, som kræver en computer, der altid er tændt. Brugere melder om falske pulser
ved forkert ledningsføring eller manglende pull-up.

- https://esp32.co.uk/esp32-water-meter-home-assistant-esphome/
- https://community.home-assistant.io/t/using-esphome-to-build-a-water-flow-rate-meter/119380

## Mail fra boardet

| Bibliotek | Hvad det gør | Kilde |
|---|---|---|
| ESP Mail Client (mobizt) | Sender mail over SMTP fra ESP32. Findes i Arduinos biblioteksstyring. | https://github.com/mobizt/ESP-Mail-Client |
| ReadyMail (mobizt) | Nyere bibliotek af samme forfatter, brugt i nyere vejledninger. | https://randomnerdtutorials.com/esp32-send-email-smtp-server-arduino-ide/ |

Gmail kræver en særlig adgangskode til apps. En bruger melder, at ældre vejledninger ikke virker længere.

## Lignende projekter at læse

- En vandmåler med webside, bygget i Arduino: https://www.codeproject.com/Articles/5375679/A-DIY-Web-Enabled-Water-Meter
- Flowkontrol med ESP32, webside og alarmgrænse: https://elektormagazine.com/labs/esp32-swimming-pool-water-flow-control

## Sessionens anbefaling (ikke Jacobs afgørelse)

FlowSensor til målingen og ReadyMail eller ESP Mail Client til mailen, i egen kode på boardet. Det passer
til afgørelsen om, at overvågningen ligger på boardet og ikke kræver en computer, der altid er tændt.
