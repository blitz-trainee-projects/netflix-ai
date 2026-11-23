## 1.2

<img src="docs/assets/img.png" alt="Blitz" width="800">

## 1.3

1. Een token is het volgende stukje data of tekst dat een LLM voorspeld. Tokens worden gebruikt omdat individuele letters genereren kost te veel tijd/rekenkracht, en woorden gebruiken is niet handig omdat het model dan een enorme woordenlijst zou moeten bijhouden.
2. Het vertrouwen van het model komt voor uit hoe goed het een patroon denkt te herkennen uit zijn training data. Dit is niet direct verbonden met de waarheid, het betekent alleen dat het model een patroon denkt te zien. Omdat de antwoorden die AI gebaseerd is op trainingsdata die echt klopt, kan het heel overtuigend klinken, ook al is het misschien fout.
3. Training is als het model nieuwe data te zien krijgt en het model daarop aanpast. Interference is alleen het gebruiken van het model om iets te genereren. Als een normaal persoon Claude gebruikt is dit interference en leert Claude hier niet van.
4. In een nieuwe chat is de context window weer leeg, en dat is waar 'herinneringen' opgeslagen worden.
5. Als de context window vol is vallen er dingen uit, waardoor claude dingen vergeet waar het eerst rekening mee hield.
6. Claude weet veel van algemene kennis en populaire codeertalen, zoals wat het 'print' commando is in Python of wat de hoofdstad is van Frankrijk. Het is minder goed in recente zaken, zoals het nieuws van vanochtend (mits er geen internet connectie is), en obscure onderwerpen waar maar weinig trainingdata over is, zoals niche wetenschappelijk onderzoek in een klein onderzoeksveld.
7. AI-modellen hebben een knowledge cutoff, tot wanneer hun trainingsdata reikt. Informatie die heel nieuw is kan daarom soms niet in het model staan. Als je vraag om nieuwe dingen op netflix kan het zijn dat het model dat nog niet geleerd heeft.

## 1.4

1. Claude weet de regiseurs en bijna alle personages in avengers endgame, zonder ze op internet op te zoeken. Van de Nederlandse film Minoes weet het alleen de 2 hoofdrollen en directeur, en zegt het verder niet veel te weten.
2. Claude bewaart de films in eerste instantie in een .md bestand. Ik heb Claude dit bestand laten verwijderen. Zelfs met een groot PDF kan Claude de lijst zich aan het einde nog herinneren, de context window is best groot, en waarschijnlijk compresst claude de data goed. In een ander gesprek wist het niet meer dat er een lijst was.
3. Het kost claude iets meer tijd dan normaal, maar het geeft een beschrijving van endgame die voldoet aan de eisen.