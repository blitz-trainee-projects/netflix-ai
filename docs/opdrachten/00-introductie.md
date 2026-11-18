<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Welkom bij Netflix-AI

Je hebt de afgelopen weken een backend gebouwd en een frontend erbij. Nu komt er een nieuwe laag bij: **AI**. Niet als magie, maar als een stuk software dat je aanroept, test en controleert, net als je eigen API.

Het doel is dat je na tien dagen snapt **hoe** een taalmodel werkt, **wanneer** je het kunt vertrouwen en **hoe** je ermee bouwt. Ook leer je je eigen werk met AI te versnellen, met Claude Code.

## Wat je leert

- **Hoe een LLM werkt**: tokens, next-token prediction, training en inference, het context window.
- **De Claude API**: berichten sturen, system prompts, modellen kiezen en wat het kost.
- **Prompting**: een goede prompt schrijven en meten of hij beter is, met een eval.
- **RAG**: Claude laten antwoorden op basis van jouw eigen films, met embeddings.
- **Responsible AI**: hallucinaties, prompt injection, privacy en de EU AI Act.
- **Claude Code**: bouwen met een AI-agent, met plan mode, CLAUDE.md, branches en PR's.
- **Skills, MCP en tool use**: Claude zelf acties laten uitvoeren op je backend, onder jouw toezicht.

## Wat je al moet kennen

- Je eigen backend: de endpoints voor `/plans` en `/movies`.
- Python, `.env`-bestanden en Git in PyCharm.

## Hoe het traject werkt

Elke stap hoort bij één dag in je leerplan. Een dag ziet er zo uit:

1. **Blauw: samen.** Je trainer legt het onderwerp uit.
2. **Groen: cursus.** Je volgt de cursus van [Claude Academy](https://academy.claude.com) die bij de stap staat. Maak ook de oefeningen en de quiz. Bij een cursus krijg je een badge.
3. **Groen: opdracht.** Je past het toe in deze repo.

**Per stap doe je dit:**

1. Maak een branch, bijvoorbeeld `stap-02-eerste-api-call`.
2. Werk de opdrachten af. Elk onderdeel eindigt met een **Klaar als**-lijst.
3. Open een **pull request** naar `main`. Je trainer reviewt je werk.
4. Geef een korte **demo** en beantwoord de vragen die erbij horen.
5. Verwerk de feedback, merge en begin aan de volgende stap.

Is een dag te kort? Maak dan eerst de **Klaar als**-punten af en sla de onderdelen met **Extra** over.

## Werken met AI

**Je mag AI gebruiken, ook om code te laten schrijven.** In dit traject is AI zelfs het onderwerp. Er zijn wel afspraken:

1. **Snap wat je commit.** In de demo vraagt je trainer waarom iets werkt. "Dat deed de AI" is geen antwoord.
2. **Schrijf antwoorden in je eigen woorden.** AI mag uitleggen, maar de antwoorden in `antwoorden/` schrijf je zelf. Daar gaat het om je eigen begrip.
3. **Controleer wat AI zegt.** Een taalmodel kan overtuigend klinken en toch fout zitten. In stap 1 leer je waarom.
4. **Houd het simpel.** Stelt AI een framework voor zoals LangChain? Doe het dan zonder. Alles in dit traject kan met de `anthropic`-library en gewone Python.

## Kosten

AI-API's kosten geld per gebruik. Je maakt je eigen accounts aan:

| Account | Waarvoor | Kosten |
|---|---|---|
| [Claude Console](https://platform.claude.com) | De Claude API (stap 2 tot 10) en Claude Code (stap 7 tot 10) | Je koopt vooraf tegoed. Voor stap 2 tot 6 is het kleinste bedrag ruim genoeg. Claude Code gebruikt meer. |
| [Voyage AI](https://dash.voyageai.com) | Embeddings voor RAG (stap 4) | De eerste 200 miljoen tokens zijn gratis bij de voyage-4-modellen. Daar kom je niet doorheen. |
| [claude.ai](https://claude.ai) | Chatten met Claude (stap 1 en 6) | Gratis account is genoeg om te beginnen. |

**Zet altijd een bestedingslimiet** in de Console. Dat leer je in stap 2.

## Overzicht

| Stap | Onderwerp | Wat er nieuw is |
|---|---|---|
| 1 | [Hoe een LLM werkt](stap-01-hoe-een-llm-werkt.md) | Tokens, next-token prediction, kennis, context window |
| 2 | [Je eerste API-call](stap-02-eerste-api-call.md) | Account, API-key, Messages API, system prompt, modellen en kosten |
| 3 | [Prompting en evals](stap-03-prompting-en-evals.md) | Goede prompts, XML-tags, voorbeelden, chain-of-thought, meten met een eval |
| 4 | [Filmadviseur met RAG](stap-04-rag-filmadviseur.md) | Embeddings, zoeken op betekenis, antwoorden op basis van je eigen data |
| 5 | [Responsible AI](stap-05-responsible-ai.md) | Prompt injection, hallucinaties, secrets, AVG, AI Act, risicoanalyse |
| 6 | [Claude als werkplek](stap-06-claude-als-werkplek.md) | Projects, Artifacts, Research |
| 7 | [Bouwen met Claude Code](stap-07-claude-code.md) | Installeren, CLAUDE.md, plan mode, permissies |
| 8 | [Branch, PR en AI-code reviewen](stap-08-pr-en-review.md) | Feature op een branch, zelf reviewen, tests |
| 9 | [Skills en MCP](stap-09-skills-en-mcp.md) | Een eigen skill, een MCP-server voor je backend |
| 10 | [Netflix-assistent met tool use](stap-10-tool-use-en-agents.md) | Tools, de agent loop, toezicht, subagents |

## Bronnen

Deze bronnen gebruik je het hele traject als naslag. Ze zijn in het Engels.

| Bron | Soort | Waarvoor |
|---|---|---|
| [Claude Academy](https://academy.claude.com) | Cursussen | De cursus bij elke stap |
| [Claude API-docs](https://platform.claude.com/docs) | Docs | Alles over de API |
| [Modellen](https://platform.claude.com/docs/en/about-claude/models/overview) en [prijzen](https://platform.claude.com/docs/en/about-claude/pricing) | Docs | Welk model, wat het kost |
| [Prompt engineering-tutorial](https://github.com/anthropics/courses) | Notebooks | Extra oefenen met prompts |
| [Claude Code-docs](https://code.claude.com/docs) | Docs | Alles over Claude Code |

---

[Stap 1 – Hoe een LLM werkt →](stap-01-hoe-een-llm-werkt.md)
