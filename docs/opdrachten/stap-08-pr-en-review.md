<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 8 – Branch, PR en AI-code reviewen

*Dinsdag 1/12*

**Doel:** je laat Claude Code een feature bouwen op een branch en je reviewt de code zelf voordat iemand anders dat doet. AI schrijft snel, maar **jij** bent verantwoordelijk voor wat er in `main` komt.

**Cursus:** [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action) (Claude Academy, 1 uur)

**Branch:** `stap-08-filters`

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Diff** | Het verschil tussen twee versies van je code: welke regels erbij kwamen en welke weg zijn. |
| **Code review** | Iemand anders (of jij zelf) leest je wijzigingen voordat ze in `main` komen. |
| **Test** | Code die controleert of je code doet wat het moet doen. Met `pytest` draai je ze allemaal tegelijk. |

---

## De feature van vandaag

In stap 4 zag je dat je adviseur niets kan met "korter dan 95 minuten" of "voor een kind van zes". Dat los je nu op met **filters**:

- `POST /advies` krijgt twee optionele velden: `max_minuten` en `leeftijd`.
- Eerst filter je de films met code: niet langer dan `max_minuten`, en `minimum_age` niet hoger dan `leeftijd`.
- Daarna zoek je op betekenis, alleen in de films die overblijven.

---

## 8.1 De cursus

### Opdracht

Volg [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action).

### Klaar als

- [ ] Je hebt de cursus afgerond.

---

## 8.2 Laat het bouwen

### Opdracht

1. Maak in PyCharm de branch `stap-08-filters`.
2. Beschrijf de feature hierboven aan Claude Code. Laat het eerst een plan maken.
3. Vraag Claude Code ook om **tests** met `pytest` voor het filteren. De tests mogen geen echte API-calls doen.
4. Laat Claude Code een commit maken met een duidelijke commit message.

### Klaar als

- [ ] De feature werkt in Postman.
- [ ] De tests slagen.

---

## 8.3 Review het zelf

### Opdracht

Open de diff in PyCharm (**Git** → **Log**, of de tab **Commit**). Loop elke gewijzigde regel langs met deze checklist en schrijf je bevindingen op:

- [ ] **Snap ik het?** Kan ik elke regel uitleggen?
- [ ] **Doet het wat gevraagd is?** Niet minder, en ook niet meer.
- [ ] **Randgevallen.** Wat gebeurt er bij `leeftijd` 0? Bij `max_minuten` 0? Als er na het filteren geen films over zijn?
- [ ] **Fouten.** Wat gebeurt er als je backend uit staat? Als Voyage of Claude een fout geeft?
- [ ] **Secrets.** Staan er geen keys of wachtwoorden in de code?
- [ ] **Overbodig.** Nieuwe libraries, bestanden of code die niet nodig zijn?
- [ ] **Tests.** Testen ze echt iets? Zet in de filtercode bewust een fout en kijk of een test faalt.

Push je branch en open een pull request. Zet **minstens drie** review-opmerkingen bij je eigen PR op GitHub, op de regels waar ze over gaan. Los ze daarna op, met of zonder Claude Code.

### Klaar als

- [ ] Je PR heeft minstens drie eigen review-opmerkingen, en die zijn opgelost.
- [ ] Je hebt gezien dat een test faalt als de code fout is.

---

## 8.4 Tweede mening

### Opdracht

Vraag Claude Code in een **nieuwe sessie** om je branch te reviewen. Vergelijk het met je eigen review in `antwoorden/stap-08-review.md`:

1. Wat vond Claude Code dat jij miste?
2. Wat vond jij dat Claude Code miste?
3. Welke opmerkingen van Claude Code waren onzin of overdreven?
4. Wat neem je mee naar je volgende review?

### Klaar als

- [ ] De vier vragen zijn beantwoord.

---

## Oplevering stap 8

- **Pull request** met de filters, tests, je eigen review-opmerkingen en `antwoorden/stap-08-review.md`. Je trainer reviewt daarna ook.
- **Demo:** laat een vraag met en zonder filter zien. Laat een test falen en weer slagen.
- **Vragen die je in de demo kunt verwachten:**
  - "Waarom filter je met code en niet met een betere prompt?"
  - "Een AI heeft de code en de tests geschreven. Wat is daar het risico van?"
  - "Wat was je belangrijkste eigen review-opmerking?"

---

[← Stap 7 – Bouwen met Claude Code](stap-07-claude-code.md) · [Stap 9 – Skills en MCP →](stap-09-skills-en-mcp.md)
