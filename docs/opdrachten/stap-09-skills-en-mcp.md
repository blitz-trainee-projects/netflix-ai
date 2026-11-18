<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 9 – Skills en MCP

*Woensdag 2/12*

**Doel:** je breidt Claude Code uit: met een **skill** leer je het een vaste werkwijze, met een **MCP-server** geef je het toegang tot je eigen Netflix-backend.

**Cursussen:** [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills) (1 uur) en [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) (1 uur)

**Branch:** `stap-09-skills-en-mcp`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Skill** | Een map met een `SKILL.md`: instructies die Claude gebruikt zodra een taak erbij past. Zo hoef je ze niet elke keer opnieuw uit te leggen. |
| **MCP** | Model Context Protocol: een standaard waarmee je een AI-app koppelt aan een andere applicatie, zoals je backend. |
| **MCP-server** | Jouw programma dat tools (acties), resources (gegevens) en prompts aanbiedt via MCP. |
| **MCP-client** | De AI-app die de server gebruikt, zoals Claude Code of Claude Desktop. |
| **Connector** | Een kant-en-klare koppeling in Claude, zoals met Google Drive of GitHub. Onder de motorkap is dat ook MCP. |

**CLAUDE.md, skill of MCP?**

| | Wanneer gebruik je het? |
|---|---|
| **CLAUDE.md** | Afspraken die **altijd** gelden in dit project. |
| **Skill** | Een werkwijze voor een **bepaald soort taak**, die alleen geladen wordt als hij nodig is. |
| **MCP** | Claude moet iets **doen** of **ophalen** in een ander systeem. |

---

## 9.1 De cursussen

### Opdracht

Volg [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills) en [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol).

### Klaar als

- [ ] Je hebt beide cursussen afgerond.

---

## 9.2 Je eigen skill

### Opdracht

In stap 8 maakte je een review-checklist. Maak er een skill van, zodat Claude Code elke review op jouw manier doet.

1. Maak `.claude/skills/review/SKILL.md` in deze repo.
2. Schrijf bovenin een `name` en een `description`. De description bepaalt wanneer Claude de skill gebruikt: maak duidelijk dat hij bij een code review hoort.
3. Zet je checklist uit stap 8 erin, aangevuld met wat je leerde in 8.4. Zeg ook hoe de review eruit moet zien: bijvoorbeeld een lijst per bestand, met de belangrijkste punten bovenaan.
4. Test het: start een nieuwe sessie en vraag "Review mijn laatste commit." Gebruikt Claude Code je skill? Zie je dat aan het resultaat?

### Klaar als

- [ ] Claude Code gebruikt je skill bij een review, zonder dat je hem bij naam noemt.
- [ ] De skill staat in git, zodat je trainer hem kan zien.

---

## 9.3 Een MCP-server voor je backend

### Opdracht

Maak `mcp_server.py`, een MCP-server met de Python-SDK, zoals in de cursus. Voeg `mcp` toe aan `requirements.txt`. De server biedt drie tools aan:

| Tool | Wat het doet |
|---|---|
| `lijst_films` | Geeft alle films, via `get_movies()` |
| `adviseer` | Beantwoordt een vraag met je adviseur uit stap 4 |
| `film_toevoegen` | Voegt een film toe, via `add_movie()` |

Schrijf bij elke tool een duidelijke beschrijving en goede namen voor de parameters. Daar kiest Claude op.

1. Test je server met de **MCP Inspector**, zoals in de cursus.
2. Koppel hem aan Claude Code met `claude mcp add`. Kijk in de [docs](https://code.claude.com/docs/en/mcp) hoe dat werkt. Gebruik de Python uit je `.venv`.
3. Vraag Claude Code: "Welke films hebben we voor kinderen onder de 10?" en "Voeg de film Up uit 2009 toe." Kijk welke tools het gebruikt en controleer het resultaat in je backend.

> **Let op.** Met `film_toevoegen` kan Claude Code je database aanpassen. Lees elke toestemmingsvraag. Denk terug aan stap 5: wat als er een prompt injection in een filmbeschrijving staat?

### Klaar als

- [ ] Je server werkt in de MCP Inspector.
- [ ] Claude Code kan via je server films opvragen en toevoegen.

---

## 9.4 Nadenken

### Opdracht

Maak `antwoorden/stap-09-skills-en-mcp.md` en beantwoord:

1. Wat is het verschil tussen je MCP-server en je `POST /advies` uit stap 7? Wanneer kies je welke?
2. Waarom zou je `film_verwijderen` wel of niet als tool aanbieden?
3. Noem twee andere skills die je in je werk zou willen hebben.

### Klaar als

- [ ] De drie vragen zijn beantwoord.

---

## Oplevering stap 9

- **Pull request** met je skill, `mcp_server.py` en `antwoorden/stap-09-skills-en-mcp.md`.
- **Demo:** laat Claude Code een review doen met je skill, en een film toevoegen via je MCP-server.
- **Vragen die je in de demo kunt verwachten:**
  - "Hoe weet Claude wanneer het je skill moet gebruiken?"
  - "Wat is het verschil tussen een MCP-tool en een gewoon REST-endpoint?"
  - "Wie bepaalt of een tool echt wordt uitgevoerd: Claude of jij?"

---

[← Stap 8 – Branch, PR en AI-code reviewen](stap-08-pr-en-review.md) · [Stap 10 – Netflix-assistent met tool use →](stap-10-tool-use-en-agents.md)
