<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 3 – Prompting en evals

*Dinsdag 24/11*

**Doel:** je schrijft een goede prompt en je **meet** of hij beter is dan een slechte prompt. Niet op gevoel, maar met een eval.

**Cursus:** [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), module 3 **Prompt engineering techniques** en module 2 **Prompt evaluation**

**Branch:** `stap-03-prompting-en-evals`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Prompt** | Alles wat je Claude geeft: system prompt, vraag, voorbeelden en data. |
| **XML-tags** | Labels als `<film>...</film>` in je prompt. Zo ziet Claude wat instructie is en wat data. |
| **Few-shot** | Een paar voorbeelden van goede antwoorden meegeven in je prompt. |
| **Chain-of-thought** | Claude eerst laten nadenken en daarna pas laten antwoorden. |
| **Prompt chaining** | Een taak opknippen in meerdere calls. De output van de ene is de input van de volgende. |
| **Eval** | Een test voor je prompt: je laat hem op een vaste set voorbeelden los en geeft elk antwoord een score. |
| **Code-based grading** | Een score die je met code berekent, zoals "is dit geldige JSON?". |
| **Model-based grading** | Een score die een ander model geeft, zoals "bevat deze tekst een spoiler?". |

---

## De opdracht van vandaag

Je Netflix wil bij elke film een **teaser** tonen: een korte, pakkende tekst die nieuwsgierig maakt. En een **genre**, zodat je kunt filteren. De eisen:

1. De output is JSON: `{"teaser": "...", "genre": "..."}`.
2. De teaser is Nederlands en maximaal twee zinnen.
3. Het genre komt uit deze lijst: `actie`, `animatie`, `documentaire`, `drama`, `horror`, `komedie`, `romantiek`, `sciencefiction`, `thriller`, `oorlog`.
4. De teaser verklapt niets van het einde.
5. De teaser past bij de leeftijd van de film: geen griezelige taal bij een film voor alle leeftijden.

---

## 3.1 De cursus

### Opdracht

Volg module 3 en daarna module 2 van [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api). Module 3 laat zien hoe je een prompt beter maakt, module 2 hoe je meet dat hij beter is.

### Klaar als

- [ ] Je hebt beide modules en de quizzen afgerond.

---

## 3.2 Films in je database

### Opdracht

Voor deze stap en de volgende heb je genoeg films nodig.

1. Start je backend.
2. Run `scripts/films_laden.py`. Het zet 37 films uit `data/films.json` in je database. Films met een titel die al bestaat, slaat het over.
3. Controleer het met Postman of in je browser: `http://127.0.0.1:8000/movies`.

### Klaar als

- [ ] Je backend geeft minstens 37 films terug.

---

## 3.3 De slechte prompt

### Opdracht

Maak `stappen/stap3_teaser.py` met een functie `maak_teaser(film: dict) -> str`. Begin met deze prompt, zonder system prompt:

```
Schrijf een teaser en genre voor de film {title}.
```

Run hem op vijf films en kijk naar de output. Hoeveel van de vijf eisen haalt hij?

### Klaar als

- [ ] Je hebt de output van vijf films bekeken en kunt zeggen wat er misgaat.

---

## 3.4 De eval

### Opdracht

Maak `stappen/stap3_eval.py`. Het script laat `maak_teaser` los op **alle** films uit je backend en geeft een score.

1. **Code-based grading.** Schrijf per eis een check die je met code kunt doen: is het geldige JSON, staan beide velden erin, staat het genre in de lijst, zijn het maximaal twee zinnen?
2. **Model-based grading.** Laat `claude-haiku-5-5` per teaser beoordelen of er een spoiler in zit en of de toon past bij de leeftijd. Laat het model een score van 1 tot 10 geven, in JSON, met een korte reden.
3. Print per film de scores en aan het eind het gemiddelde.

Run de eval op je slechte prompt. Dat is je **nulmeting**.

> **Tip.** Een eval met 37 films kost een paar cent per run met Haiku. Gebruik voor `maak_teaser` en de beoordelaar daarom Haiku.

### Klaar als

- [ ] Je eval draait op alle films en print een gemiddelde score.
- [ ] Je hebt de score van de slechte prompt opgeschreven.

---

## 3.5 De goede prompt

### Opdracht

Verbeter je prompt stap voor stap. Run na **elke** verbetering je eval opnieuw en houd de score bij.

1. **Duidelijk en specifiek.** Geef Claude een rol, context ("teasers voor een streamingdienst"), de vijf eisen en de genrelijst.
2. **XML-tags.** Zet de filmgegevens in `<film>...</film>`. Geef ook de beschrijving, het jaar en de leeftijd mee, niet alleen de titel.
3. **Voorbeelden.** Geef twee voorbeelden van een goede teaser in het juiste JSON-formaat (few-shot).
4. **Chain-of-thought.** Laat Claude eerst in `<analyse>` nadenken over genre en toon, en daarna het JSON in `<antwoord>` geven. Haal het antwoord er met code uit.
5. **Prompt chaining** *(Extra)*. Bepaal eerst in één call het genre en schrijf in een tweede call de teaser, met het genre als input.

### Klaar als

- [ ] Je hebt minstens stap 1 tot en met 4 gedaan en na elke stap de eval gedraaid.
- [ ] Je beste prompt scoort duidelijk hoger dan je nulmeting.

---

## 3.6 Resultaten

### Opdracht

Maak `antwoorden/stap-03-prompts.md` met:

1. Een tabel: versie van de prompt, gemiddelde score, en de kosten per run (tokens uit `usage`).
2. Welke verbetering hielp het meest? Welke het minst?
3. Werd chain-of-thought beter **en** duurder? Is het dat waard?
4. Bij welke film ging het steeds mis, en waarom denk je dat?

### Klaar als

- [ ] De tabel en de vier vragen staan in het bestand.

---

## Oplevering stap 3

- **Pull request** met `stap3_teaser.py`, `stap3_eval.py` en `antwoorden/stap-03-prompts.md`.
- **Demo:** run je eval op de slechte en de beste prompt en laat het verschil zien.
- **Vragen die je in de demo kunt verwachten:**
  - "Waarom is een eval beter dan zelf vijf antwoorden lezen?"
  - "Kun je een model zijn eigen werk laten beoordelen? Wat is het risico?"
  - "Waarom helpen XML-tags?"
  - "Wanneer knip je een taak op in meerdere calls?"

---

[← Stap 2 – Je eerste API-call](stap-02-eerste-api-call.md) · [Stap 4 – Filmadviseur met RAG →](stap-04-rag-filmadviseur.md)
