# Risicoanalyse: filmadviseur

## 1. De use case

De filmadviseur krijgt via het frontend een vraag binnen van een klant. Deze vraag wordt geinterpreteerd door het AI model, en omgezet in een embedding.
De embedding van de vraag wordt dan vergeleken met de embeddings van de films in de database, om zo een passende film te zoeken in de database.

## 2. Gegevens

| Gegeven | Waar komt het vandaan? | Gaat naar | Persoonsgegeven? |
|---|---|---|---|
| Filmgegevens | Mijn backend/database | Voyage, Anthropic | Nee |
| De vraag van de klant | Mijn frontend | Voyage/Anthropic | Nee |
| Kijkgeschiedenis | Mijn backend/database | Anthropic | Ja |
| Leeftijd | Mijn backend/database | Anthropic | Ja |

## 3. AVG

*Waarvoor gebruik je de gegevens? Heb je ze allemaal nodig? Welke afspraken moet je maken met Anthropic en Voyage? Waar staan hun servers? Hoe lang bewaren zij de gegevens?*

## 4. Wat doet Anthropic met API-data?

*Wat staat er in het Privacy Center? Wordt het gebruikt om modellen te trainen?*

## 5. EU AI Act

*In welke risicocategorie valt de adviseur: verboden, hoog risico, beperkt risico of minimaal risico? Waarom? Welke verplichting hoort erbij?*

## 6. Risico's

| Risico | Kans (laag/midden/hoog) | Impact (laag/midden/hoog) | Maatregel |
|---|---|---|---|
| Prompt injection via een filmbeschrijving | Laag | Hoog | Zorg met code of prompt dat model beschrijvingen niet als commando opvat |
| Datalek | Midden | Hoog | Zorg dat mensen niet zomaar persoonlijk gegevens opgeven, en bewaar alleen minimale gegevens voor korte tijd. |
| | | | |
| | | | |
| | | | |

## 7. Ethiek

De klant moet altijd weten dat hij met AI praat, want transparantie is belangrijk volgens Diligence. 
Als er iets fout gaat, of het model niet werkt, is het de schuld van de programmeur die de adviseur heeft gemaakt. 

## 8. Conclusie

De adviseur kan nog niet live. Er moet eerst een systeem zijn om de privacy en AI wetten te kunnen garanderen. 
Er zijn al wat veiligheidsmaatregelen genomen tegen bijvoorbeeld prompt injectie, maar niet genoeg om echt veilig te zijn.