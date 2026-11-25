<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 2 – Je eerste API-call

*Maandag 23/11*

**Doel:** je roept Claude aan vanuit Python, je snapt wat er in een request en een response zit en je weet wat een call kost.

**Cursus:** [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), module 1: **Accessing Claude with the API**

**Branch:** `stap-02-eerste-api-call`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Messages API** | Het endpoint waarmee je Claude een bericht stuurt. Een gewone HTTP-POST, net als bij je eigen backend. |
| **API-key** | Je wachtwoord voor de API. Wie je key heeft, betaalt met jouw tegoed. Hij hoort in `.env`, nooit in je code. |
| **System prompt** | Instructies voor Claude die voor het hele gesprek gelden, zoals "je bent een filmexpert". |
| **Multi-turn** | Een gesprek van meerdere berichten. De API onthoudt niets: je stuurt elke keer het hele gesprek opnieuw mee. |
| **Temperature** | Hoe "willekeurig" een model een volgend token kiest. Bij oudere modellen stel je dit zelf in. Bij de nieuwste Claude-modellen kan dat niet meer. |
| **Effort** | Hoeveel moeite Claude doet: hoe lang hij nadenkt voordat hij antwoordt. Laag is sneller en goedkoper, hoog is grondiger. |
| **Streaming** | Het antwoord komt binnen terwijl het gemaakt wordt, token voor token. |
| **Usage** | Hoeveel input- en output-tokens een call gebruikte. Daarop betaal je. |

---

## 2.1 Account en API-key

### Opdracht

1. Maak een account op [platform.claude.com](https://platform.claude.com), de Claude Console.
2. Koop tegoed bij **Billing**. Het kleinste bedrag is genoeg voor stap 2 tot 6.
3. Zet bij **Limits** een maandelijkse bestedingslimiet, zodat een fout in je code nooit veel geld kan kosten.
4. Maak bij **API keys** een key met de naam `netflix-ai`. Je ziet hem maar één keer: kopieer hem meteen.
5. Zet de key in je `.env` bij `ANTHROPIC_API_KEY`.

> **Let op.** Plak je key nooit in een chat, ook niet in een chat met AI. Is je key toch ergens terechtgekomen? Verwijder hem dan in de Console en maak een nieuwe.

### Klaar als

- [ ] Je hebt tegoed en een bestedingslimiet.
- [ ] Je key staat in `.env` en nergens anders.

---

## 2.2 De cursus

### Opdracht

Volg module 1 van [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api). De cursus gebruikt Jupyter notebooks. Jij schrijft gewone Python-bestanden in `stappen/`. De code is verder hetzelfde.

Twee verschillen met de cursus:

- **Je key.** Lees hem uit `config.py`, zoals je backend zijn databasewachtwoord leest: `Anthropic(api_key=settings.anthropic_api_key)`.
- **Het model.** Gebruik `claude-haiku-5-5`. Dat is het snelste en goedkoopste model. In 2.6 vergelijk je het met de andere modellen.

### Klaar als

- [ ] Je hebt module 1 en de quiz afgerond.

---

## 2.3 Eerste call

### Opdracht

Maak `stappen/stap2_eerste_call.py`. Stuur Claude één vraag over films en print:

- het antwoord (de tekst);
- de `stop_reason`;
- het aantal input- en output-tokens uit `usage`.

Zet daarna `max_tokens` op 20. Wat gebeurt er met het antwoord en met de `stop_reason`?

### Klaar als

- [ ] Je script print het antwoord, de `stop_reason` en de tokens.
- [ ] Je kunt uitleggen wat er gebeurde bij `max_tokens` 20.

---

## 2.4 System prompt en een gesprek

### Opdracht

Maak `stappen/stap2_chat.py`: een chat in het **Run**-venster van PyCharm.

1. Vraag met `input()` om een bericht en stuur het naar Claude. Print het antwoord. Herhaal dat tot je `stop` typt.
2. Geef Claude een system prompt: hij is een medewerker van jouw Netflix en praat alleen over films en series. Vraagt iemand iets anders, dan zegt hij dat vriendelijk.
3. Zorg dat Claude het gesprek onthoudt. Je moet daarvoor zelf een lijst met berichten bijhouden.

Test het zo: vertel Claude je naam en vraag twee berichten later hoe je heet. Haal daarna het bijhouden van berichten weg en probeer het opnieuw.

### Klaar als

- [ ] Je chat onthoudt het gesprek.
- [ ] Je kunt uitleggen waarom Claude zonder je berichtenlijst niets onthoudt.
- [ ] Vraag je om een recept voor pannenkoeken, dan blijft Claude bij films.

---

## 2.5 Effort en streaming

### Opdracht

1. **Temperature.** In de cursus zie je `temperature`. Probeer het: vraag "Bedenk een titel voor een nieuwe Nederlandse thriller." met `temperature=0`. Je krijgt een fout. Lees de foutmelding. Haal `temperature` daarna weg en stel de vraag drie keer. Krijg je drie keer dezelfde titel?
2. **Effort.** Bij de nieuwste modellen stel je niet de willekeur in, maar hoeveel Claude nadenkt. Dat doe je met `output_config={"effort": "low"}`. Stel deze vraag met `"low"` en daarna met `"high"`: "Iemand vond Interstellar en Inception mooi, maar houdt niet van lange films. Welke film raad je aan en waarom?" Vergelijk het antwoord, de tijd en de output-tokens uit `usage`.
3. **Streaming.** Zet streaming aan in je chat uit 2.4. Wat merk je als gebruiker?

> **Tip.** De cursus is gemaakt met oudere modellen. Werkt iets uit de cursus niet, lees dan eerst de foutmelding. Die zegt meestal precies wat er mis is.

### Klaar als

- [ ] Je kunt uitleggen waarom `temperature=0` een fout geeft.
- [ ] Je kunt uitleggen wanneer je een lage en wanneer een hoge effort kiest.
- [ ] Je chat streamt het antwoord.

---

## 2.6 Modelkeuze en kosten

### Opdracht

Maak `stappen/stap2_modellen.py`. Haal een film op met `get_movies()` uit `netflix_api.py` en vraag Claude om een wervende omschrijving van drie zinnen. Doe dat met:

- `claude-haiku-5-5`
- `claude-sonnet-5-5`
- `claude-opus-5-5`

Meet per model hoe lang de call duurt (met `time.perf_counter()`) en lees de tokens uit `usage`. Zoek de prijzen op de [prijzenpagina](https://platform.claude.com/docs/en/about-claude/pricing) op en reken uit wat de call kostte.

Maak `antwoorden/stap-02-modellen.md` met:

1. Een tabel: model, tijd, input-tokens, output-tokens, kosten in dollar, en je oordeel over de omschrijving.
2. Wat kost het per model om voor **10.000 films** een omschrijving te maken?
3. Welk model kies je voor die 10.000 omschrijvingen, en welk model voor een moeilijke klantvraag? Waarom?
4. **Andere aanbieders.** Zoek de prijzen op van één model van een andere aanbieder, bijvoorbeeld [Google Gemini](https://ai.google.dev/pricing) of OpenAI. Hoe verhoudt dat zich? Waar let je op, behalve de prijs?

> **Let op.** Bij de nieuwste modellen tellen de tokens waarmee het model "nadenkt" ook als output-tokens. Dat zie je terug in `usage`.

### Klaar als

- [ ] De tabel is ingevuld voor drie modellen.
- [ ] Je hebt een keuze gemaakt voor beide situaties en kunt die uitleggen.

---

## Oplevering stap 2

- **Pull request** met je drie scripts en `antwoorden/stap-02-modellen.md`.
- **Demo:** laat je chat zien. Laat zien dat Claude je naam onthoudt en bij films blijft.
- **Vragen die je in de demo kunt verwachten:**
  - "Wat gebeurt er als iemand je API-key vindt?"
  - "Wordt een gesprek duurder naarmate het langer wordt? Waarom?"
  - "Wat is het verschil tussen een system prompt en een gewoon bericht?"
  - "Waarom zou je niet altijd het slimste model gebruiken?"

---

[← Stap 1 – Hoe een LLM werkt](stap-01-hoe-een-llm-werkt.md) · [Stap 3 – Prompting en evals →](stap-03-prompting-en-evals.md)
