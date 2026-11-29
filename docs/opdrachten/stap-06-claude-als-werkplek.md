<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Stap 6 – Claude als werkplek

*Vrijdag 27/11*

**Doel:** je gebruikt Claude zelf slim als werkplek: met een project vol context, Artifacts en Research. En je blijft kritisch op wat eruit komt.

**Cursus:** [Claude 101](https://academy.claude.com/courses/claude-101) (Claude Academy, 2,5 uur)

**Branch:** `stap-06-claude-als-werkplek`

Vandaag schrijf je geen code. Doe 6.4 en vraag 4 van 6.5 pas **ná** deel 1 van de opdracht *Architectuurstijlen*, waarin je zelfstandig de vier architectuurstijlen op je eigen backend toepast. Eerst je eigen oordeel, dan de bronnen.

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

Aan het eind van deel 1 van de opdracht *Architectuurstijlen* heb je vijf zinnen over je eigen backend geschreven (vraag 4 van 6.5). Nu toets je die zinnen aan bronnen. Research schrijft je oordeel niet, Research controleert het.

### Opdracht

1. Gebruik Research (of anders gewoon zoeken op het web in Claude) voor deze vraag:

   > In 2023 zei Amazon Prime Video dat het van microservices terugging naar een monoliet. Wat gebeurde er precies, en wat zeggen critici daarover?

2. Lees het rapport. Lees daarnaast zelf deze drie bronnen:
   - [InfoQ: Prime Video switched from serverless to EC2 and ECS](https://www.infoq.com/news/2023/05/prime-ec2-ecs-saves-costs/), een neutraal verslag
   - [DHH: Even Amazon can't make sense of serverless or microservices](https://world.hey.com/dhh/even-amazon-can-t-make-sense-of-serverless-or-microservices-59625580), een uitgesproken mening
   - [The Stack over de reactie van Adrian Cockcroft](https://www.thestack.technology/prime-video-monolith-architecture-debate-bad-takes-adrian-cockcroft/), de nuance
3. Schrijf per bron één regel: wat is volgens deze bron het échte probleem? Lag het aan microservices, aan serverless, of aan een verkeerde keuze voor dit soort werk?
4. Lees [Completing the Netflix Cloud Migration](https://about.netflix.com/en/news/completing-the-netflix-cloud-migration) (Netflix, 2016). Welke reden noemt Netflix om over te stappen? Heb jij die reden ook?
5. Vergelijk het Research-rapport met wat je zelf gelezen hebt. Noemt Claude een bron die je niet kunt openen, of zegt een bron iets anders dan Claude erover schrijft?

Lukt het niet om een bron te openen, schrijf dan op welke het was en wat je wél kon vinden. Ook dat is bronnen controleren.

### Klaar als

- [ ] Je hebt per bron (InfoQ, DHH, The Stack, Netflix) één regel opgeschreven.
- [ ] Je weet welke van je vijf zinnen door een bron gesteund worden, en welke je zou aanpassen.

---

## 6.5 Reflectie

### Opdracht

Maak `antwoorden/stap-06-claude.md` met:

1. Hoe verschilden de antwoorden met en zonder project? Waarom?
2. Welke fouten vond je in de Artifacts en in het Research-rapport?
3. Voor welke taken in je werk ga je een project gebruiken?
4. Je eigen conclusie over je backend, in vijf zinnen: monolith, modular monolith of iets anders? Schrijf deze zinnen aan het eind van deel 1 van de opdracht *Architectuurstijlen*, **vóór** 6.4. Zet er na 6.4 onder:
   - je regels per bron uit 6.4;
   - welke zin je na het lezen zou aanpassen, en waarom. Of waarom alle vijf blijven staan.

### Klaar als

- [ ] De vier vragen zijn beantwoord, met screenshots van je project en Artifacts.
- [ ] In je vijf zinnen noem je minstens één concreet ding uit je eigen code, zoals je `UnitOfWork` of je ene database.

---

## Oplevering stap 6

- **Pull request** met `antwoorden/stap-06-claude.md` en je screenshots. Heb je 6.1 t/m 6.3 al opgeleverd? Maak dan een nieuwe pull request voor 6.4 en vraag 4 van 6.5.
- **Demo:** laat je project zien en één Artifact, met de fout die je vond.
- **Vragen die je in de demo kunt verwachten:**
  - "Wat is het verschil tussen een project en RAG uit stap 4?"
  - "Welke bestanden zou je **niet** in een project zetten?"
  - "Hoe weet je of een bron in een Research-rapport echt bestaat?"
  - "Wijs in je backend de plek aan waar een transactie zou breken als films en de filmadviseur twee aparte processen waren."
  - "Was Prime Video een verhaal over microservices of over serverless?"

---

[← Stap 5 – Responsible AI](stap-05-responsible-ai.md) · [Stap 7 – Bouwen met Claude Code →](stap-07-claude-code.md)
