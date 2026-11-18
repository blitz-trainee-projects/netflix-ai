<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 7 – Bouwen met Claude Code

*Maandag 30/11*

**Doel:** je bouwt een feature met Claude Code: je geeft het de juiste context, laat het eerst een plan maken, stuurt bij en controleert wat het doet.

**Cursus:** [Claude Code 101](https://academy.claude.com/courses/claude-code-101) (Claude Academy, 1,5 uur)

**Branch:** `stap-07-claude-code`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Claude Code** | Een AI-agent in je terminal. Hij leest je code, voert commando's uit en past bestanden aan. |
| **Sessie** | Eén gesprek met Claude Code. Een nieuwe sessie begint zonder geheugen, net als een nieuwe chat. |
| **CLAUDE.md** | Een bestand in je repo met afspraken en uitleg voor Claude Code. Het wordt bij elke sessie gelezen. |
| **Plan mode** | Claude Code onderzoekt en maakt een plan, maar verandert nog niets. Jij keurt het plan goed. |
| **Permissies** | Claude Code vraagt toestemming voordat het iets doet, zoals een bestand aanpassen of een commando uitvoeren. |

---

## 7.1 De cursus en installatie

### Opdracht

1. Volg [Claude Code 101](https://academy.claude.com/courses/claude-code-101).
2. Installeer Claude Code met de [installatie-instructies](https://code.claude.com/docs/en/setup) voor Windows. Je gebruikt hiervoor voor het eerst de terminal: in PyCharm is dat het tabblad **Terminal** onderin.
3. Start Claude Code in de map van deze repo met `claude` en log in met je **Claude Console-account**. Claude Code betaalt dan van hetzelfde tegoed als je API-calls.

> **Kosten.** Claude Code gebruikt veel meer tokens dan je eigen scripts, omdat het je code leest. Kijk na je eerste sessie in de Console bij **Usage** wat het kostte. Controleer of je bestedingslimiet nog goed staat.

### Klaar als

- [ ] Je hebt de cursus afgerond.
- [ ] `claude` start in de map `netflix-ai`.

---

## 7.2 CLAUDE.md

### Opdracht

1. Typ `/init`. Claude Code bekijkt je repo en schrijft een `CLAUDE.md`.
2. Lees het bestand. Klopt het? Haal weg wat niet klopt.
3. Voeg je eigen afspraken toe, bijvoorbeeld:
   - Antwoord en schrijf commentaar in het Nederlands.
   - Keys komen altijd uit `config.py`, nooit uit de code.
   - Geen nieuwe libraries zonder het eerst te vragen.
   - Mijn backend draait op poort 8000 en heeft deze endpoints: ...
4. Start een nieuwe sessie en vraag: "Wat weet je over dit project?"

### Klaar als

- [ ] `CLAUDE.md` staat in je repo, met minstens drie eigen afspraken.

---

## 7.3 Je filmadviseur als API

### Opdracht

Je filmadviseur uit stap 4 werkt alleen in het **Run**-venster. Je frontend kan hem nog niet gebruiken. Laat Claude Code er een API van maken.

1. Zet Claude Code in **plan mode** (`Shift+Tab` tot je *plan mode* ziet).
2. Vraag om een plan voor:
   - een bestand `adviseur.py` met de functies `zoek_films` en `adviseer` uit stap 4, zodat je ze kunt hergebruiken;
   - een FastAPI-app `api.py` met `POST /advies`, die `{"vraag": "..."}` binnenkrijgt en `{"antwoord": "...", "films": [...]}` teruggeeft;
   - de app draait op poort **8001**, omdat je backend al op 8000 draait.
3. **Lees het plan kritisch.** Snap je elke stap? Is het niet te groot? Stuur bij waar nodig.
4. Keur het plan goed en laat Claude Code het bouwen. Lees bij elke toestemmingsvraag wat het wil doen.
5. Test `POST /advies` met Postman.

### Klaar als

- [ ] `POST /advies` op poort 8001 geeft een antwoord en een lijst films.
- [ ] Je hebt het plan minstens één keer aangepast voordat je het goedkeurde.
- [ ] Je kunt elke regel in `api.py` uitleggen.

---

## 7.4 Permissies

### Opdracht

Schrijf in `antwoorden/stap-07-claude-code.md`:

1. Welke toestemmingsvragen kreeg je? Wat heb je goedgekeurd en wat niet?
2. Wat zou je **nooit** automatisch goedkeuren? Denk aan bestanden verwijderen, `git push` of je `.env` lezen.
3. Wat kostte je sessie, en hoe kun je dat de volgende keer lager houden?
4. Wat stond er in het plan dat je hebt aangepast, en waarom?

### Klaar als

- [ ] De vier vragen zijn beantwoord.

---

## 7.5 Extra: je frontend

### Opdracht

Laat Claude Code in je **netflix-frontend** een component maken waarmee je de adviseur een vraag stelt via `POST /advies`. Denk aan CORS: welke app moet je frontend nu toestaan?

---

## Oplevering stap 7

- **Pull request** met `CLAUDE.md`, `adviseur.py`, `api.py` en `antwoorden/stap-07-claude-code.md`.
- **Demo:** laat `POST /advies` werken in Postman en laat je `CLAUDE.md` zien.
- **Vragen die je in de demo kunt verwachten:**
  - "Waarom eerst plan mode, en niet meteen laten bouwen?"
  - "Wat is het verschil tussen CLAUDE.md en een system prompt?"
  - "Welke bestanden heeft Claude Code aangepast? Hoe weet je dat?"

---

[← Stap 6 – Claude als werkplek](stap-06-claude-als-werkplek.md) · [Stap 8 – Branch, PR en AI-code reviewen →](stap-08-pr-en-review.md)
