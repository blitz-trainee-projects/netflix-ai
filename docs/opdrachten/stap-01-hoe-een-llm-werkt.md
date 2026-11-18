<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 1 – Hoe een LLM werkt

*Vrijdag 20/11*

**Doel:** je kunt in je eigen woorden uitleggen hoe een taalmodel een antwoord maakt, wat het wel en niet weet, en waarom het soms overtuigend fout zit.

**Cursus:** [AI capabilities and limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations) (Claude Academy, 3,5 uur, met quiz)

**Branch:** `stap-01-hoe-een-llm-werkt`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **LLM** | Large language model: een model dat getraind is op heel veel tekst en daarmee tekst kan voorspellen. Claude is een LLM. |
| **Token** | Het stukje tekst waarmee een model rekent. Vaak een deel van een woord. "Netflixabonnement" is meerdere tokens. Je betaalt per token. |
| **Next-token prediction** | Het model maakt een antwoord token voor token. Steeds kiest het een waarschijnlijk volgend token. |
| **Training** | Het maken van het model, maanden van tevoren. Hier leert het model van tekst. |
| **Inference** | Het gebruiken van het model, als jij een vraag stelt. Het model leert dan niets bij. |
| **Context window** | Alles wat het model tegelijk kan "zien": je vragen, de antwoorden en eventuele documenten. Wat er niet in staat, weet het model niet. |
| **Knowledge cutoff** | De datum tot waar het model getraind is. Van later weet het niets, tenzij jij het meegeeft. |

---

## 1.1 Repo klaarzetten

### Opdracht

1. Clone deze repository in PyCharm en maak de branch `stap-01-hoe-een-llm-werkt`.
2. Volg **De eerste keer** uit de [README](../../README.md), behalve de keys. Die komen in stap 2.
3. Start je backend en run `netflix_api.py`. Je ziet de films uit je database.

### Klaar als

- [ ] `netflix_api.py` toont de films uit je eigen backend.
- [ ] `.env` staat **niet** in de lijst met wijzigingen in PyCharm.

---

## 1.2 De cursus

### Opdracht

Volg [AI capabilities and limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations). Sla de **Try It Out**-lessen niet over: daar probeer je het zelf in Claude. Je hebt daarvoor een gratis account op [claude.ai](https://claude.ai) nodig.

Schrijf tijdens de cursus op wat je opvalt of wat je niet snapt. Neem dat mee naar de blauwe sessie.

### Klaar als

- [ ] Je hebt de quiz gehaald en de badge gekregen.
- [ ] Je hebt minstens drie vragen of opvallende dingen opgeschreven.

---

## 1.3 Kennisopdracht

### Opdracht

Maak `antwoorden/stap-01-kennis.md` en beantwoord de vragen hieronder **in je eigen woorden**. Een paar zinnen per vraag is genoeg. AI mag het je uitleggen, maar het antwoord schrijf je zelf.

1. Wat is een token? Waarom rekent een model niet gewoon met woorden of letters?
2. Claude maakt een antwoord token voor token. Hoe kan een antwoord dan heel overtuigend klinken en toch fout zijn?
3. Wat is het verschil tussen training en inference? Leert Claude iets van jouw gesprek?
4. Je begint een nieuwe chat. Waarom weet Claude niets meer van je vorige chat?
5. Wat gebeurt er als een gesprek heel lang wordt en niet meer in het context window past?
6. Over welke onderwerpen weet Claude veel, en waar moet je extra opletten? Geef van allebei een voorbeeld.
7. Je vraagt Claude wat er deze week nieuw is op Netflix. Wat kan er misgaan, en waarom?

### Klaar als

- [ ] Alle zeven vragen zijn beantwoord, in je eigen woorden.

---

## 1.4 Zelf proberen

### Opdracht

Probeer in [claude.ai](https://claude.ai) Claude op het verkeerde been te zetten. Schrijf in `antwoorden/stap-01-kennis.md` onder het kopje **Experimenten** per experiment op: wat je vroeg, wat Claude antwoordde en waarom het goed of fout ging. Gebruik de begrippen hierboven.

1. **Kennis.** Vraag naar een hele bekende film en daarna naar een heel onbekende film, bijvoorbeeld een Nederlandse film met weinig bezoekers. Vraag naar de regisseur en de hoofdrolspelers. Klopt het? Controleer het zelf, bijvoorbeeld op IMDb.
2. **Working memory.** Geef Claude aan het begin van een chat een lijst van tien films met een nummer. Praat daarna een tijdje over iets anders. Vraag dan welke film nummer 7 was. Open daarna een nieuwe chat en stel dezelfde vraag.
3. **Steerability.** Vraag om een filmomschrijving van precies 20 woorden, zonder de letter e. Lukt dat? Wat lukt wel en wat niet?

### Klaar als

- [ ] Je hebt drie experimenten beschreven, met je eigen uitleg waarom het ging zoals het ging.

---

## Oplevering stap 1

- **Pull request** met `antwoorden/stap-01-kennis.md` en een screenshot van je badge.
- **Demo:** laat één experiment zien en leg uit wat er gebeurde.
- **Vragen die je in de demo kunt verwachten:**
  - "Zoekt Claude het antwoord op in een database?"
  - "Waarom kan dezelfde vraag twee keer een ander antwoord geven?"
  - "Wat zou je doen als je zeker wilt weten dat een antwoord van Claude klopt?"

---

[← Introductie](00-introductie.md) · [Stap 2 – Je eerste API-call →](stap-02-eerste-api-call.md)
