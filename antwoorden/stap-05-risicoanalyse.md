# Risicoanalyse: filmadviseur

*Vul dit sjabloon in voor stap 5.5. Haal de schuingedrukte uitleg weg als je klaar bent.*

## 1. De use case

De filmadviseur krijgt via het frontend een vraag binnen van een klant. Deze vraag wordt geinterpreteerd door het AI model, en omgezet in een embedding.
De embedding van de vraag wordt dan vergeleken met de embeddings van de films in de database, om zo een passende film te zoeken in de database.

## 2. Gegevens

| Gegeven | Waar komt het vandaan? | Gaat naar | Persoonsgegeven? |
|---|---|---|---|
| Filmgegevens | Mijn backend | Voyage, Anthropic | Nee |
| De vraag van de klant | Mijn frontend | | Nee |
| Kijkgeschiedenis | Database | | Ja |
| Leeftijd | Database | | Ja |

## 3. AVG

*Waarvoor gebruik je de gegevens? Heb je ze allemaal nodig? Welke afspraken moet je maken met Anthropic en Voyage? Waar staan hun servers? Hoe lang bewaren zij de gegevens?*

## 4. Wat doet Anthropic met API-data?

*Wat staat er in het Privacy Center? Wordt het gebruikt om modellen te trainen?*

## 5. EU AI Act

*In welke risicocategorie valt de adviseur: verboden, hoog risico, beperkt risico of minimaal risico? Waarom? Welke verplichting hoort erbij?*

## 6. Risico's

| Risico | Kans (laag/midden/hoog) | Impact (laag/midden/hoog) | Maatregel |
|---|---|---|---|
| Prompt injection via een filmbeschrijving | | | |
| | | | |
| | | | |
| | | | |
| | | | |

## 7. Ethiek

*Wat als de adviseur steeds dezelfde soort films aanraadt? Wat als hij een kind een film voor 16+ aanraadt? Moet de klant weten dat hij met AI praat?*

## 8. Conclusie

*Kan de adviseur live? Onder welke voorwaarden?*
