## 1 Toestemmingsvragen

- Toestemming uvicorn en FastAPI toe te voegen (moet van CLAUDE.md)
- Toestemming requirements.txt aan te passen
- Toestemming adviseur.py te maken en schrijven
- Toestemming api.py te maken en schrijven
- Toestemming shell command te runnen om imports in api.py te controleren

Al deze verzoeken waren logisch en nodig, dus heb ik ze goedgekeurd.

## 2 Wat nooit automatisch goedkeuren

- Keur nooit zomaar goed dat Claude iets aanpast aan .env of een ander file met secrets.
- Laat Claude niet ongevraagd dingen verwijderen
- Laat Claude niet ongevraagd libraries of andere dependancies downloaden.
- Laat Claude niet git pushen zonder toestemming

## 3 Kosten sessie

De sessie kostte ongeveer 6500 tokens. Om dit lager te houden kan je een duidelijker plan maken zodat minder correcties nodig zijn.
Een beknoptere prompt gebruiken kan ook helpen tokens te besparen.

## 4 Wat is er aangepast

In het eerste plan vraag Claude wat de `adviseer()` functie moest teruggeven, maar geen van de mogelijkheden was wat het doel van de applicatie.
Ik moest daarom opnieuw input geven om uit te leggen wat ik precies terug wil krijgen van een call.