<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 6 – Claude als werkplek

*Vrijdag 27/11*

**Doel:** je gebruikt Claude zelf slim als werkplek: met een project vol context, Artifacts en Research. En je blijft kritisch op wat eruit komt.

**Cursus:** [Claude 101](https://academy.claude.com/courses/claude-101) (Claude Academy, 2,5 uur)

**Branch:** `stap-06-claude-als-werkplek`

Vandaag schrijf je geen code. In de blauwe sessie gaat het over **architectuurstijlen**. Die gebruik je in 6.4.

---

## Begrippen

| Begrip | Wat het is |
|---|---|
| **Project** | Een map in claude.ai met eigen instructies en bestanden. Elke chat in het project kent die context. |
| **Artifact** | Iets wat Claude naast de chat maakt, zoals een document, diagram of kleine app. |
| **Research** | Claude zoekt zelf op het internet, leest meerdere bronnen en schrijft er een rapport over, met bronvermelding. |

---

## 6.1 De cursus

### Opdracht

Volg [Claude 101](https://academy.claude.com/courses/claude-101). Sommige functies, zoals Research, zitten misschien niet in een gratis account. Kun je iets niet gebruiken, overleg dan met je trainer.

### Klaar als

- [ ] Je hebt de cursus afgerond.

---

## 6.2 Een project voor je Netflix

### Opdracht

1. Stel Claude in een **gewone chat** drie vragen over je backend, bijvoorbeeld: "Waar staan de business rules in mijn backend?" of "Hoe voeg ik een endpoint toe voor genres?". Bewaar de antwoorden.
2. Maak een **project** `Netflix`. Upload uit je backend-repo `docs/architectuur.md`, `docs/netflix-mvp.md` en de code van je `movies`-feature.
3. Schrijf projectinstructies: wie je bent, wat het project is, en hoe Claude moet antwoorden (bijvoorbeeld: Nederlands, kort, met code in jouw stijl).
4. Stel dezelfde drie vragen in het project.

### Klaar als

- [ ] Je project heeft instructies en minstens drie bestanden.
- [ ] Je kunt laten zien hoe de antwoorden verschillen met en zonder project.

---

## 6.3 Artifacts

### Opdracht

Vraag Claude in je project om:

1. Een **diagram** van je backend: de lagen en hoe een request erdoorheen gaat.
2. Een **one-pager** over je filmadviseur uit stap 4, voor iemand die niet kan programmeren.

Controleer beide kritisch. Klopt het diagram met je code? Staat er iets in de one-pager dat niet waar is? Schrijf op wat je moest verbeteren.

### Klaar als

- [ ] Je hebt beide Artifacts gemaakt en gecontroleerd.

---

## 6.4 Research

### Opdracht

Gebruik Research (of anders gewoon zoeken op het web in Claude) voor deze vraag:

> Een streamingdienst groeit van duizend naar tien miljoen gebruikers. Wanneer is een monolith genoeg, en wanneer stap je over op microservices?

Lees het rapport. Open minstens drie van de bronnen en controleer of ze echt zeggen wat Claude erover schrijft.

### Klaar als

- [ ] Je hebt minstens drie bronnen gecontroleerd.

---

## 6.5 Reflectie

### Opdracht

Maak `antwoorden/stap-06-claude.md` met:

1. Hoe verschilden de antwoorden met en zonder project? Waarom?
2. Welke fouten vond je in de Artifacts en in het Research-rapport?
3. Voor welke taken in je werk ga je een project gebruiken?
4. Je eigen conclusie over de vraag uit 6.4, in vijf zinnen. Wat vind je van je eigen backend: monolith, modular monolith of iets anders?

### Klaar als

- [ ] De vier vragen zijn beantwoord, met screenshots van je project en Artifacts.

---

## Oplevering stap 6

- **Pull request** met `antwoorden/stap-06-claude.md` en je screenshots.
- **Demo:** laat je project zien en één Artifact, met de fout die je vond.
- **Vragen die je in de demo kunt verwachten:**
  - "Wat is het verschil tussen een project en RAG uit stap 4?"
  - "Welke bestanden zou je **niet** in een project zetten?"
  - "Hoe weet je of een bron in een Research-rapport echt bestaat?"

---

[← Stap 5 – Responsible AI](stap-05-responsible-ai.md) · [Stap 7 – Bouwen met Claude Code →](stap-07-claude-code.md)
