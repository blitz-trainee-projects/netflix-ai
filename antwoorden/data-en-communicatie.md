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


## Tabel 2

| Manier |  |  |  | | |  |
|---|---|---|---|---|---|---|
| Films|  |  | ||||
| Abonnementen | | | ||||
| Embeddings |  | | ||||
| Kijkgeschiedenis | | |   ||||

## Tekenen read replica

## Kies aanpak

1. a
2. b
3. c
4. d
5. e

## 5 zinnen over systeem