## 1 Wat miste ik
Wat Claude heeft gevonden en ik niet:
- Zowel in api.py als adviseur.py kan je een 500 error krijgen. 
Dit moet je eigenlijk netjes oplossen met het gooien van een error met correcte code.
- Claude wees op een aantal comments die nog niet verwijderd waren
- Claude wees erop dat de test test_filter_wijzigt_originele_lijst_niet zwak kan zijn.
-  Claude wees erop dat de nep-Claude gebruikt in de tests alleen een lege lijst teruggeeft, wat sommige toekomstige tests in de weg zou kunnen zitten.

## 2 Wat miste Claude
Wat ik heb gevonden maar Claude niet:
- Een onnodige import van `os` en onnodige setdefault
- De gebruikte port staat in code, maar zou beter als secret kunnen worden gehouden.
- Een oude import die werkt, maar irritante meldingen geeft
- Embeddings van voorbeeldfilms representeren geen echte betekenis
- Functie op onlogische plek in bestand in tests.py
- Een typo

## 3 Opmerkingen Claude code 
Er waren 2 dingen die Claude zei waar ik het niet mee eens ben. Claude code dacht dat ik iets geimporteerd had zonder toestemming, terwijl dat van mijn CLAUDE.md niet mag. 
Dit klopt echter niet, ik ben om toestemming gemaakt tijdens het maken van de feature.
Verder zou Claude dat een van de tests zwak is, maar daar ben ik het niet mee eens. Dit is echter niet echt een fout


## 4 Volgende review
Bij een volgende review is het goed weer zorgvuldig naar de code te kijken, want je vind echt dingen. Ook het laten controleren door een verse sessie is handig.
Controleer echter wel reviews, en neem het niet zomaar aan. Het voornaamste dat denk ik nog beter kan is beter prompten, zodat de nieuwe sessie beter controleert. 
Dit kan door duidelijker en precieser te zijn over wat het doel van de code is, en waar hij bij het nakijken op moet letten.