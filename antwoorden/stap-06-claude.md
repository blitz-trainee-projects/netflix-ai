## 1. Verschil met project
1 Zijn de antwoorden zonder project, en 2 de antwoorden met project.

### "Waar staan de business rules in mijn backend?" 
1. Ik kan je backend nu niet doorzoeken, omdat er geen map van jouw computer gekoppeld is en er geen repository in deze sessie staat. Ik weet ook nog niet welke backend je bedoelt.
2. De business rules van je films staan in de entity DomainMovie in app/movies/domain/domain_movie.py.

### "Hoe voeg ik een endpoint toe voor genres?" 
1. Ik zie je backend nog niet, dus ik weet niet welk framework je gebruikt. Dit zijn de algemene stappen, die in bijna elk framework gelden:
2. Genres staan niet in de MVP. In netflix-mvp.md (sectie 2) staat dat er geen genres, series, gebruikers of watchlists in zitten.

### "Welke architectuurstijl heft mijn backend?" 
1. Dat kan ik nog niet vaststellen. Ik heb geen toegang tot je backend-code: er is geen map gekoppeld en geen repository in deze sessie. Ik zou niet gokken, want de architectuur is niet af te leiden uit de vragen die je stelt.
2. Je backend gebruikt nu twee stijlen door elkaar.
- Abonnementen (plans) zijn opgebouwd volgens Controller-Service-Repository (CSR). Die bestanden staan in app/controllers/, app/services/, app/repositories/, app/schemas/ en app/models/.
- Films (movies) zijn opgebouwd volgens Hexagonal architecture (ports & adapters). Die staan in app/movies/ met de mappen domain/, application/ en adapters/.


## 2. Fouten in artefact en rapport
*Fouten in het researchrapport worden toegevoegd als ik het gemaakt heb
*De onverbeterde one-pager en diagram zijn bijgevoegd in assets.

De One-pager klopt vrij goed, maar onderaan staan wat dingen waar ik nog niet tevreden over ben. Het zegt dat het model zou moeten zeggen als niks past, maar dat is niet een probleem dat ik al ben tegen gekomen.
De oplevering onderaan is niet wat ik bedoelde toen ik het bestand vroeg aan te maken, dus ik heb niet duidelijk genoeg geprompt.
De kernzin is ook iets waar ik niet specifiek om heb gevraagd, dus dat zou ook anders moeten.
Ik heb Claude gevraagd van de artefacts png te maken zodat ik ze kon bijvoegen. Dit is niet helemaal 1 op 1 gegaan, dus dat zou je beter moeten doen.
De informatie klopt, maar ik denk dat het ook grotendeels komt omdat hij het kan overnemen van de instructies van de opdracht, en niet de code zelf.

Ik heb specifiek gevraagd de backend grafiek te laten maken op basis van de code. Als gevolg heeft hij wat kleine dingen gevonden die niet klopten met de opdracht. 
Toen het artifact is omgezet naar png om bij te voegen, is echter best veel info verloren gegaan. Bij volgende prompt moet ik beter aangeven hoe je dingen omzet.
Een klein ding dat er bij zou kunnen is dat de Movie-entity mapper twee kanten op gaat, zoals wel aangegeven bij schemas <--> DTO. Ik heb niet gecontroleerd of Claude niet toch een markdown heeft
gelezen voor het maken van dit bestand. De diagram zou nog uitgebreider kunnen, als je beter aangeeft wat precies je doel is.

## 3. Welke taken project
Een project is handig voor alle taken die werken met dezelfde bestanden en context. Een eigen project voor elke app zou daarom bijvoorbeeld handig zijn.
Een apart project voor bijvoorbeeld de frontend en backend zou ook kunnen werken. te veel projecten maken is niet handig, omdat het delen van context dan zijn doel verliest. 

## 4. Conclusie 6.4
*Omdat ik nog geen les heb gehad over monoliths en microservices, stel ik deze vraag even uit.

