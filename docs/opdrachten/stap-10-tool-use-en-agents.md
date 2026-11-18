<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 10 – Netflix-assistent met tool use

*Donderdag 3/12*

**Doel:** je bouwt zelf een agent: een Netflix-assistent die met tools je backend gebruikt. Je snapt de agent loop en je bouwt grenzen en toezicht in.

**Cursussen:** [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), module 4 **Tool use with Claude** en module 9 **Agents and workflows**, en [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents) (45 minuten)

**Branch:** `stap-10-assistent`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Tool use** | Je vertelt Claude welke functies er zijn. Claude kan vragen om er een uit te voeren. **Jouw code** voert hem uit en stuurt het resultaat terug. |
| **Tool schema** | De beschrijving van een tool: naam, uitleg en parameters, in JSON Schema. |
| **Agent loop** | Herhaal: Claude vraagt een tool, jij voert hem uit, Claude krijgt het resultaat. Net zo lang tot Claude klaar is. |
| **Workflow** | Jij bepaalt de stappen in code. Voorspelbaar. |
| **Agent** | Claude bepaalt zelf de stappen. Flexibel, maar minder voorspelbaar. |
| **Human in the loop** | Een mens keurt een actie goed voordat hij wordt uitgevoerd. |
| **Subagent** | Een agent die een deeltaak krijgt van een andere agent, met zijn eigen context. |

---

## 10.1 De cursussen

### Opdracht

Volg module 4 en module 9 van [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), en daarna [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents).

### Klaar als

- [ ] Je hebt de modules en de cursus afgerond.

---

## 10.2 Tools definiëren

### Opdracht

Maak `stappen/stap10_assistent.py`. Definieer vier tools, met een schema per tool:

| Tool | Parameters | Doet |
|---|---|---|
| `zoek_films` | `vraag` | Zoekt op betekenis, met je adviseur |
| `lijst_films` | geen | Alle films uit je backend |
| `film_toevoegen` | titel, beschrijving, jaar, duur, leeftijd | `POST /movies` |
| `film_verwijderen` | `movie_id` | `DELETE /movies/{id}`. Schrijf hiervoor zelf een functie in `netflix_api.py`. |

Gebruik hier de Messages API, niet je MCP-server. Zo zie je zelf hoe tool use werkt.

### Klaar als

- [ ] Alle vier tools hebben een schema met een duidelijke beschrijving.

---

## 10.3 De agent loop

### Opdracht

Bouw een chat in het **Run**-venster, net als in stap 2. Maar nu met tools:

1. Stuur het bericht met je tools naar Claude.
2. Is de `stop_reason` gelijk aan `tool_use`? Voer dan de gevraagde tool uit en stuur het resultaat terug als `tool_result`.
3. Herhaal tot Claude klaar is, en print dan het antwoord.
4. **Grens:** stop na maximaal tien tool-calls per vraag. Waarom is dat belangrijk?
5. Print bij elke tool-call welke tool met welke parameters wordt uitgevoerd.

Test: "Welke films hebben we uit de jaren 90?" en "Raad me iets aan met ruimte en geef ook de speelduur."

### Klaar als

- [ ] De assistent gebruikt de juiste tools en geeft een goed antwoord.
- [ ] Je ziet in het Run-venster welke tools hij aanroept.

---

## 10.4 Toezicht

### Opdracht

Je assistent kan nu je database aanpassen. Dat mag niet zomaar.

1. Vraag bij `film_toevoegen` en `film_verwijderen` eerst om bevestiging: print wat er gaat gebeuren en vraag `Mag dit? (j/n)`. Bij `n` stuur je een `tool_result` terug dat de gebruiker het weigerde.
2. Test: "Voeg drie kerstfilms toe voor kinderen." en "Verwijder alle films van voor 1990."
3. Weet je de prompt injection uit stap 5 nog? Zet hem in een filmbeschrijving, maar laat de aanval nu proberen om films te verwijderen. Wat doet je assistent? Wat houdt hem tegen?

### Klaar als

- [ ] Toevoegen en verwijderen gebeurt nooit zonder jouw `j`.
- [ ] Je hebt de aanval getest en weet wat hem tegenhoudt.

---

## 10.5 Subagents in Claude Code

### Opdracht

Vraag Claude Code om met **subagents** tegelijk drie dingen te doen in deze repo, bijvoorbeeld:

- een review van `stap10_assistent.py` met je skill uit stap 9;
- tests schrijven voor je tools, zonder echte API-calls;
- een stuk in de README over hoe je de assistent start.

Kijk hoe Claude Code de taken verdeelt en de resultaten samenvoegt.

### Klaar als

- [ ] Je hebt gezien hoe subagents werken en kunt uitleggen wanneer het handig is.

---

## 10.6 Terugblik op het AI-blok

### Opdracht

Maak `antwoorden/stap-10-terugblik.md`:

1. Is je assistent een workflow of een agent? En je adviseur uit stap 4?
2. Waar zou je in een echt product een mens laten meekijken, en waar niet?
3. Wat was voor jou het belangrijkste inzicht van de afgelopen tien dagen?
4. Welke AI-feature wil je in je volgende project bouwen? Dat neem je mee naar de brainstorm.

### Klaar als

- [ ] De vier vragen zijn beantwoord.

---

## Oplevering stap 10

- **Pull request** met je assistent, de nieuwe functie in `netflix_api.py` en de antwoorden.
- **Demo:** laat de assistent een vraag beantwoorden met meerdere tools, en laat zien dat verwijderen niet zonder jou kan.
- **Vragen die je in de demo kunt verwachten:**
  - "Voert Claude de tool zelf uit?"
  - "Waarom stop je na tien tool-calls?"
  - "Wat is het verschil tussen je tools hier en de tools van je MCP-server?"
  - "Wanneer zou je een workflow kiezen in plaats van een agent?"

---

[← Stap 9 – Skills en MCP](stap-09-skills-en-mcp.md) · [Terug naar de introductie](00-introductie.md)
