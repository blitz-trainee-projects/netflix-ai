## 1 tabel

| Versie | gemiddelde score| kosten | 
|---|---|---|
| basis | 4.00 | input=18206, output=24302 | 
| Duidelijk en specifiek | 9.30 | input=13729, output=18975 | 
| XML-tags | 9.27 | input=13406, output=18216 |
| Voorbeelden | 9.29 | input=13063, output=18345 |
| Chain-of-thought | 9.25 | input=13515, output=18984 |

## 2 verbeteringen
In de basis maakte het bestand nooit een JSON, en faalde de code check daardoor steeds. Na de clear stap geeft hij wel een JSON file terug, waardoor de score veel hoger wordt.
De tags, voorbeelden en chain of thought lijken weinig verschil te maken. Dit kan ook komen omdat ik ze nog niet optimaal geimplementeerd heb.

## 3 chain of thought
Bij mij is chain of thought iets duurder, maar verbeterd de resultaten niet echt. het is dus niet de moeite waard.

## 4 bij welke film mis
In de eerste run had alles een slechte score. In de tweede run was de Lion king het slechts met een 5 voor model.
In de latere runs is Lion King beter, en er valt niet een film heel erg op.