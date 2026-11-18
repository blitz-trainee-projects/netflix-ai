<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 4 – Filmadviseur met RAG

*Woensdag 25/11*

**Doel:** je bouwt een filmadviseur die vragen beantwoordt op basis van **jouw** films. Je snapt wat embeddings zijn en hoe je op betekenis zoekt.

**Cursus:** [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), module 5: **RAG and Agentic Search**

**Branch:** `stap-04-rag-filmadviseur`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **RAG** | Retrieval Augmented Generation. Eerst zoek je de relevante stukken op (retrieval), daarna geef je die aan Claude om een antwoord te maken (generation). |
| **Embedding** | Een lijst getallen (een vector) die de **betekenis** van een tekst weergeeft. Teksten die op elkaar lijken, hebben vectors die dicht bij elkaar liggen. |
| **Cosine similarity** | Een getal tussen -1 en 1 dat zegt hoe dicht twee vectors bij elkaar liggen. Hoe hoger, hoe meer de teksten op elkaar lijken. |
| **Chunk** | Een stuk tekst dat je apart embedt. Bij lange documenten knip je in stukken. Bij jouw films is één film één chunk. |
| **Lexical search** | Zoeken op letterlijke woorden, zoals `LIKE` in SQL. BM25 is daar een slimme versie van. |

---

## 4.1 De cursus

### Opdracht

Volg module 5 van [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api). De cursus gebruikt Voyage AI voor embeddings, net als jij. Claude zelf maakt geen embeddings.

### Klaar als

- [ ] Je hebt module 5 afgerond.
- [ ] Je kunt in één zin uitleggen wat een embedding is.

---

## 4.2 Voyage-account

### Opdracht

1. Maak een account op [dash.voyageai.com](https://dash.voyageai.com).
2. Maak een API-key en zet hem in je `.env` bij `VOYAGE_API_KEY`.
3. Voeg `voyage_api_key` toe aan je code: `voyageai.Client(api_key=settings.voyage_api_key)`.

Gebruik het model `voyage-4-lite`. De eerste 200 miljoen tokens zijn gratis. Zonder betaalmethode mag je maar weinig calls per minuut doen. Embed daarom al je films in **één** call: `embed()` accepteert een lijst teksten.

### Klaar als

- [ ] Je Voyage-key staat in `.env`.

---

## 4.3 Je films embedden

### Opdracht

Maak `stappen/stap4_rag.py`.

1. Haal je films op met `get_movies()`.
2. Maak per film één tekst, bijvoorbeeld: `"Interstellar (2014, 169 min, 12+): Een groep astronauten..."`.
3. Embed alle teksten in één call, met `input_type="document"`.
4. Sla de films met hun embedding op in `data/embeddings.json`. Bestaat dat bestand al, lees het dan in en sla de call over. Dat bespaart tijd en tokens.

Bekijk één embedding. Hoe lang is de lijst? Kun je er iets aan aflezen?

> **Tip.** Bouw paden vanaf de hoofdmap, dan werkt je script altijd: `from config import ROOT` en dan `ROOT / "data" / "embeddings.json"`.

### Klaar als

- [ ] `data/embeddings.json` bestaat en bevat alle films.
- [ ] De tweede keer dat je het script runt, doet het geen call naar Voyage.

---

## 4.4 Zoeken op betekenis

### Opdracht

Schrijf een functie `zoek_films(vraag: str, aantal: int = 3) -> list[dict]`:

1. Embed de vraag, met `input_type="query"`.
2. Bereken de cosine similarity met elke film. Met `numpy` is dat `np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))`.
3. Geef de films met de hoogste score terug.

Test met deze vragen en print per vraag de drie films met hun score:

- "iets spannends in de ruimte"
- "een vrolijke film voor een kind van zes"
- "Nederlandse film over de oorlog"
- "film met dinosaurussen"
- "een film korter dan 95 minuten"

Bij welke vraag gaat het mis? Waarom kan zoeken op betekenis dat niet goed?

### Klaar als

- [ ] `zoek_films` geeft voor de eerste vier vragen logische films.
- [ ] Je kunt uitleggen waarom de laatste vraag misgaat.

---

## 4.5 Antwoorden met Claude

### Opdracht

Schrijf een functie `adviseer(vraag: str) -> str`:

1. Zoek de drie beste films met `zoek_films`.
2. Geef ze aan Claude in `<films>...</films>`, samen met de vraag.
3. Geef Claude een system prompt: hij is filmadviseur van jouw Netflix, raadt **alleen** films uit `<films>` aan en zegt het eerlijk als er niets past.

Test met de vragen uit 4.4 en met:

- "Heb je iets met Tom Cruise?" (staat niet in je films)
- "Ik wil een horrorfilm, maar ik ben tien jaar."

### Klaar als

- [ ] De adviseur raadt alleen films uit je eigen database aan.
- [ ] Past er niets, dan zegt hij dat in plaats van een film te verzinnen.

---

## 4.6 Extra: filters en BM25

### Opdracht

1. **Filters.** Los de vraag "korter dan 95 minuten" op met code: filter eerst op `duration_minutes` en `minimum_age`, en zoek daarna op betekenis.
2. **BM25.** Installeer `rank-bm25` en zoek op letterlijke woorden. Vergelijk het met je embeddings bij "Batman" en bij "iets om bij te huilen". Wanneer wint welke?

---

## 4.7 Nadenken

### Opdracht

Maak `antwoorden/stap-04-rag.md` en beantwoord:

1. Je hebt 37 films. Die passen makkelijk in één prompt. Waarom zou je dan nog RAG gebruiken? En bij 300.000 films?
2. Wat moet er gebeuren als er een film bij komt in je backend?
3. Wat zou er gebeuren als een filmbeschrijving foute informatie bevat?

### Klaar als

- [ ] De drie vragen zijn beantwoord.

---

## Oplevering stap 4

- **Pull request** met `stap4_rag.py` en `antwoorden/stap-04-rag.md`. `data/embeddings.json` komt niet in git: dat regelt `.gitignore` al.
- **Demo:** stel je adviseur drie vragen, waaronder één waar geen film bij past.
- **Vragen die je in de demo kunt verwachten:**
  - "Waarom is `input_type` anders bij de films en bij de vraag?"
  - "Wat is het verschil tussen zoeken met embeddings en `LIKE '%ruimte%'` in SQL?"
  - "Waarom moet Claude alleen films uit `<films>` aanraden? Wat gebeurt er anders?"

---

[← Stap 3 – Prompting en evals](stap-03-prompting-en-evals.md) · [Stap 5 – Responsible AI →](stap-05-responsible-ai.md)
