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

Je gebruikt de persoonsgegevens om de performance van de filmadviseur beter te maken. Je hebt de kijkgeschiedenis niet nodig, maar het maakt het model wel veel beter. 
De leeftijd is wel nodig, om te voorkomen dat kinderen films aanbevolen krijgen die ze niet mogen zien.

Het is volgens AVG verplicht een verwerkingsovereenkomst te hebben met AI-toolaanbieders. Je moet dus afsprraken hebben met Anthropic en voyage over hoe ze data opslaan.

De servers van Anthropic die data opslaan staan in Amerika, maar verwerking kan gebeuren op meerdere plekken in Europa. VoyageAI is ook gevestigd in Amerika.

Claude bewaart data in chats voor 30 dagen nadat je een gesprek hebt verwijderd. Dit kan een aantal jaar worden als je ervoor kiest je data aan Anthropic te geven voor verbetering van hun modellen.
Inputs/outputs worden 2 jaar bewaard.\
Voyage bewaart gegevens niet voor een vooraf bepaalde tijd, maar alleen zolang ze nodig zijn. Inloggegevens voor services bestaan zolang de service bestaat, en ingevoerde gegevens worden bewaard tot je ze verwijdert of een eventuele wettelijke bewaartermijn is overschreden.

## 4. Wat doet Anthropic met API-data?

Er is een optie model improvement die bepaalt of je input gebruikt wordt om een model te trainen.

## 5. EU AI Act

De adviseur is een chatbot, en dat valt denk ik onder limited risk. Hier zitten regels aan vast, maar niet zo sterk als high-risk.
Gebruikers moeten weten dat het een AI is.

## 6. Risico's

| Risico | Kans (laag/midden/hoog) | Impact (laag/midden/hoog) | Maatregel |
|---|---|---|---|
| Prompt injection via een filmbeschrijving | Laag | Hoog | Zorg met code of prompt dat model beschrijvingen niet als commando opvat |
| Weggeven persoonlijke data | Midden | Hoog | Bewaar geen persoonlijke gegevens inn de trainingdata van een AI model. Check output of het geen persoonlijke gegevens weggeeft |
| Probleem met supply chain | Groot | Midden | Hou dependancies goed in de gaten en verifieer inputdata bij trainen.|
| Data and Model Poisoning | Midden | Midden | verifieer inputdata en oorsprong zorgvuldig bij trainen/embedden |
| Improper Output Handling | Midden | Laag | Valideer en check output op gevaarlijke/foute dingen |

## 7. Ethiek

De klant moet altijd weten dat hij met AI praat, want transparantie is belangrijk volgens Diligence. 
Als er iets fout gaat, of het model niet werkt, is het de schuld van de programmeur die de adviseur heeft gemaakt. 

## 8. Conclusie

De adviseur kan nog niet live. Er moet eerst een systeem zijn om de privacy en AI wetten te kunnen garanderen. 
Er zijn al wat veiligheidsmaatregelen genomen tegen bijvoorbeeld prompt injectie, maar niet genoeg om echt veilig te zijn.