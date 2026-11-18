<img src="docs/assets/blitz-logo.png" alt="Blitz" width="200">

# Netflix-AI

Je hebt een Netflix-backend gebouwd en een frontend erbij. Nu voeg je **AI** toe. Je leert hoe een taalmodel werkt, hoe je Claude vanuit Python aanroept en hoe je met Claude Code bouwt. Alles wat je maakt, praat met je eigen backend: aan het eind heb je een filmadviseur en een Netflix-assistent die zelf films kan opzoeken en toevoegen.

Elke stap hoort bij een dag in je leerplan en begint met een cursus van [Claude Academy](https://academy.claude.com). Daarna pas je het geleerde toe in deze repo.

## Begin hier

1. Lees de [introductie](docs/opdrachten/00-introductie.md).
2. Start met [stap 1 – Hoe een LLM werkt](docs/opdrachten/stap-01-hoe-een-llm-werkt.md).

## Stappen

| Stap | Dag | Onderwerp | Claude Academy |
|---|---|---|---|
| 1 | vr 20/11 | [Hoe een LLM werkt](docs/opdrachten/stap-01-hoe-een-llm-werkt.md) | AI capabilities and limitations |
| 2 | ma 23/11 | [Je eerste API-call](docs/opdrachten/stap-02-eerste-api-call.md) | Building with the Claude API, module 1 |
| 3 | di 24/11 | [Prompting en evals](docs/opdrachten/stap-03-prompting-en-evals.md) | Building with the Claude API, module 3 en 2 |
| 4 | wo 25/11 | [Filmadviseur met RAG](docs/opdrachten/stap-04-rag-filmadviseur.md) | Building with the Claude API, module 5 |
| 5 | do 26/11 | [Responsible AI](docs/opdrachten/stap-05-responsible-ai.md) | AI Fluency: Framework & Foundations |
| 6 | vr 27/11 | [Claude als werkplek](docs/opdrachten/stap-06-claude-als-werkplek.md) | Claude 101 |
| 7 | ma 30/11 | [Bouwen met Claude Code](docs/opdrachten/stap-07-claude-code.md) | Claude Code 101 |
| 8 | di 1/12 | [Branch, PR en AI-code reviewen](docs/opdrachten/stap-08-pr-en-review.md) | Claude Code in action |
| 9 | wo 2/12 | [Skills en MCP](docs/opdrachten/stap-09-skills-en-mcp.md) | Introduction to agent skills, Introduction to MCP |
| 10 | do 3/12 | [Netflix-assistent met tool use](docs/opdrachten/stap-10-tool-use-en-agents.md) | Building with the Claude API, module 4 en 9, Introduction to subagents |

## Structuur

```
netflix-ai/
├── README.md
├── requirements.txt
├── env.example         ← voorbeeld; je eigen .env komt nooit in git
├── config.py           ← leest je keys en het adres van je backend uit .env
├── netflix_api.py      ← werkend voorbeeld: praat met je eigen backend
├── data/
│   └── films.json      ← 37 films om je database mee te vullen
├── scripts/
│   └── films_laden.py  ← zet de films uit films.json in je backend
├── stappen/            ← hier komen je eigen scripts, per stap
├── antwoorden/         ← hier komen je antwoorden, tabellen en reflecties
└── docs/
    └── opdrachten/     ← de opdrachten per stap
```

## Lokaal starten

Net als bij je backend doe je alles in PyCharm. Pas vanaf stap 7 gebruik je de terminal, voor Claude Code.

**De eerste keer**

1. Clone deze repository in PyCharm, net als je backend. Gebruik [stap 1 van de Git-handleiding](https://github.com/blitz-trainee-projects/netflix-backend/blob/main/docs/git/00-git-in-pycharm.md) in je backend-repo.
2. Maak een virtual environment met Python 3.13, op dezelfde manier als bij je backend.
3. Open `requirements.txt` en klik op **Install requirements**.
4. Maak in de hoofdmap een bestand `.env` en kopieer de inhoud van `env.example` erin. De keys vul je in stap 2 en 4 in.

**Elke keer**

1. Start je **backend** in je andere PyCharm-venster, met `run.py`. Veel stappen hebben je films nodig.
2. Klik in dit project met rechts op een script en kies **Run**. Om te testen of alles werkt: run `netflix_api.py`. Je ziet dan de films uit je backend.

## Mijn fouten en oplossingen

Schrijf hier fouten op die je tegenkwam en hoe je ze oploste, net als in je backend.

1.
