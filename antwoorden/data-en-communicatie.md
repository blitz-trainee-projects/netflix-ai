## Tekening aanroep

Alles is synchroon. De Netflix backend vroeg expliciet geen async te gebruiken, en Anthropic en voyageAI clients zijn ook synchroon.  

Zie tekening1 onder assets.

## 4 vragen
1. Het hele process is synchroon, dus alle calls moeten op elkaar wachten. 
2. De titel van de film staat in de azure database en de embedding. 
3. De adviseur kent een film als hij in de embedding staat. Als er geen embedding is maakt de adiveur contact met de backend, anders leest hij alleen de embedding.
4. De database van de backend is de bron, waar nieuwe films bijkomen/weggaan en worden geupdate. De embedding is een kopie.

## Tabel 1

| Gegeven | Wat staat er? | Passend model | Waarom past het |
|---|---|---|---|
| Films| Filmtitels met gegevens | Relatie | Zijn gestructureerde data met een duidelijke betekenis, dus past bij relationele structuur|
| Abonnementen | Abonnementen met hun prijs en max aantal| Relatie| Zijn gestructureerde data met een duidelijke betekenis, dus past bij relationele structuur |
| Embeddings | Filmgegevens en hun embedding | Vector| Embedding zijn per definitie een ruimte aan vectoren|
| Kijkgeschiedenis | Welke films bekekenis zijn, wanneer en door wie| Wide column| Is geschikt voor time-series, zoals kijkgeschiedenis|

## Wijziging

Zie tekening2 in assets.

## Tabel 2

| Manier | Waarop wacht POST |  Adviseur plat |  Backend crash | Tijd to kennen| Extra draaien | Lokaal testen |
|---|---|---|---|---|---|---|
| in POST| niks extra| eventbericht gaat verloren| niks terug| snel| code in frontend of  api om meteen te embedden + embedding| ja|
| Webhook | niks extra| eventbericht gaat verloren| hook event bericht teruggegeven, maar geen data| snel| Hook aanbrengen in database| nee|
| Outbox|  niks extra| eventbericht gaat verloren| geen data terug, dus geen eventbericht| middel| aanpassen reactie database en samenvoegen data en eventbericht| ja|
| Queue| wachten tot event uit queue verwerkt| event blijft in queue tot weer online| event blijft in queue tot backend weer online en data is teruggegeven   | langzaam| de queue| nee|

## Tekenen read replica
Burstable wordt niet gesupport .

## Kies aanpak

1. Als de film snel in de databse moet staan, is meteen embedden het snelst, maar ook het meest risico op fouten en desynchronisatie tussen de embedding(replica) en de database
2. Met 4 seconden is er genoeg tijd voor meer complexe opties. Om de frontend draaiend te houden kan je beter geen embedding maken in de frontend zelf. Met een queue gaat het bijna altijd goed, en kan er niks vastlopen, ook niet als de backend crasht.
3. Voor een betaling is een webhook handig, omdat het belangrijk is voor de gebruiker om te weten dat de betaling voltooid is. Op deze manier weet de gebruiker dit, zelfs als er iets misgaat met het ophalen van data.
4. Voor een grote hoeveelheid calls is een webhook niet handig, en elke call individueel embedden ook niet. Een outbox is hier handig, om niet uit synchroom te raken, of de queue overvol te stoppen.
5. Met een trage service helpt een queue, zodat mneerdere agents tegelijk aan de queue kunnen werken om het sneller te laten gaan.

## 5 zinnen over systeem
Gegevens staan momenteel in de database en de embedding.