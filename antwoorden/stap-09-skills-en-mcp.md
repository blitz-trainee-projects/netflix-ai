## 1 Verschil mcp en POST

Een mcp server is een verzameling van tools, resources en prompts bedoelt om te communiceren met een externe service.
De server is waar al deze tools worden bewaard en bijgehouden, maar je hebt een sessie in een client nodig om deze tools te gebruiken.

POST /advies is een endpoint. Het wordt gebruikt bij een HTTP verzoek, en is onderdeel van een API. 

Om met de backend te communiceren kan je of een api-verzoek doen of connectie maken via een mcp server. 
Het api-verzoek is makkelijker voor een simpele operatie die al in je backend is ingebouwd. 
Als een meer complexe taak wil doen die niet al is ingebouwd in de backend, is een mcp server handiger. Het biedt meer mogelijkheden en je hoeft niet je backend aan te passen als een bepaald endpoint niet bestaat. 

## 2 `film_verwijderen` als tool

Film verwijderen is gevaarlijk, omdat er automatisch wordt bepaald of een tool gebruikt wordt of niet.
Als Claude per ongeluk denkt dat het de verwijdertool moet gebruiken kan je data kwijtraken zonder dat het de bedoeling is.
Het is daarom beter er geen tool van te maken, tenzij je kan garanderen dat de tool om toestemming vraagt voordat hij iets verwijdert.

## 3 Andere skills

Andere nuttige skills zijn bijvoorbeeld een skill voor het maken van nieuwe code, en om een samenvatting/uitleg te geven van bepaalde bestanden/code.