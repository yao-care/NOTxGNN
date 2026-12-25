---
layout: default
title: Pegaspargase
parent: Kun modellprediksjon (L5)
nav_order: 314
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "PEGASPARGASE"
predicted_indications: ["pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "follicular lymphoma", "methylcobalamin deficiency type cblE", "lymphoid neoplasm", "Hodgkins lymphoma", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive"]
description: "Pegaspargase: predikert ny indikasjon Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma (evidensnivå L5). Opprinnelig indikasjon: Precursor Cell Lymphoblastic Leukemia-Lympho…"
---

# Pegaspargase
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **7** stk.
{: .fs-6 .fw-300 }

---

## Innholdsfortegnelse
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Farmasøytens vurderingsrapport

</div>

## Pegaspargase: Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma
{: .text-alpha }

## Enkel oppsummering

Pegaspargase er en pegylert form av enzymet L-asparaginase og brukes mot **prekursor-lymfoblastisk leukemi/lymfom** som del av kombinasjonskjemoterapi. TxGNN-modellen gir høy score for "prekursor-lymfoblastisk lymfom/leukemi", men dette er den samme sykdommen som den godkjente indikasjonen, slik at det er bruk innenfor godkjenning og ikke ekte repurposing. Evidensen er omfattende: **31 kliniske studier** og **20 publikasjoner** er knyttet til denne prediksjonen, inkludert flere fase 3-studier der pegaspargase inngår i behandlingsregimet.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Precursor Cell Lymphoblastic Leukemia-Lymphoma |
| Predikert ny indikasjon | Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma |
| TxGNN-prediksjonsscore | 0.9995 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Gå videre med sikkerhetstiltak (Proceed with Guardrails) |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pegaspargase (uoffisiell oversettelse): «L-asparaginase er et enzym som katalyserer omdannelsen av aminosyren L-asparagin til asparaginsyre og ammoniakk. Den farmakologiske effekten av ONCASPAR antas å være basert på drap av leukemiceller på grunn av uttømming av plasmaasparagin.» Engelsk originaltekst: "L-asparaginase is an enzyme that catalyzes the conversion of the amino acid L-asparagine into aspartic acid and ammonia. The pharmacological effect of ONCASPAR is thought to be based on the killing of leukemic cells due to depletion of plasma asparagine." ([DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce), versjon av 2024-10-07; hentet 2026-11-19). Basert på kjent informasjon virker pegaspargase ved å bryte ned sirkulerende asparagin. Lymfoblaster har lavt uttrykk av asparaginsyntetase og er avhengige av asparagin utenfra, slik at uttømming av aminosyren fører til selektiv celledød i leukemiceller.

Siden prediksjonen gjelder den allerede godkjente indikasjonen, er mekanismen den samme. Pegaspargase inngår i flerlegemiddelregimer for akutt lymfoblastisk leukemi (ALL), og fase 3-studier som NCT00967057, NCT00103285 og NCT02003222 bruker slike regimer. Effekten av pegaspargase alene kan likevel ikke isoleres i disse studiene, fordi den er blandet med kombinasjonsbehandlingen.

---

## Evidens fra kliniske studier

Under er et utvalg av de mest relevante av de 31 studiene. De fleste tester regimer der pegaspargase inngår, ikke pegaspargase alene.

<!-- review:begin no-lic-20261031-pegaspargase-1 -->

> **Kontrollrettelse (2026-10-31)**: Opprinnelig sto det: «Merk: Markedsstatusen "kun avregistrert" bør kontrolleres med tanke på tilgjengelighet i regionen.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-10-31). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261031-pegaspargase-1 -->

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT00967057](https://clinicaltrials.gov/study/NCT00967057) | Fase 3 | Fullført | 470 | ALLR3: internasjonal studie ved residivert/refraktær ALL hos unge, delvis randomisert, regime med pegylert asparaginase |
| [NCT00103285](https://clinicaltrials.gov/study/NCT00103285) | Fase 3 | Fullført | 5377 | Randomiserte kjemoterapiregimer ved nydiagnostisert standardrisiko B-prekursor ALL |
| [NCT02003222](https://clinicaltrials.gov/study/NCT02003222) | Fase 3 | Aktiv, rekrutterer ikke | 488 | Blinatumomab lagt til kjemoterapi (inkl. pegaspargase) ved nydiagnostisert BCR-ABL-negativ B-ALL hos voksne |
| [NCT05602194](https://clinicaltrials.gov/study/NCT05602194) | Fase 3 | Aktiv, rekrutterer ikke | 440 | Levokarnitin for å forebygge asparaginase-assosiert levertoksisitet hos ungdom og unge voksne |
| [NCT00905034](https://clinicaltrials.gov/study/NCT00905034) | Fase 2 | Fullført | 37 | MOAD (metotreksat, vinkristin, pegylert asparaginase, deksametason) ved residivert ALL |
| [NCT00890656](https://clinicaltrials.gov/study/NCT00890656) | Fase 2 | Fullført | 90 | Utvidet hyper-CVAD ved residivert ALL |
| [NCT01005914](https://clinicaltrials.gov/study/NCT01005914) | Fase 2 | Avsluttet tidlig | 11 | PEG-asparaginase lagt til hyper-CVAD hos voksne med nydiagnostisert ALL |
| [NCT03643276](https://clinicaltrials.gov/study/NCT03643276) | Fase 3 | Rekrutterer | 5000 | AIEOP-BFM ALL 2017 for barn og ungdom |
| [NCT03914625](https://clinicaltrials.gov/study/NCT03914625) | Fase 3 | Aktiv, rekrutterer ikke | 6720 | Blinatumomab med kjemoterapi (inkl. pegaspargase) ved standardrisiko B-ALL |
| [NCT01403415](https://clinicaltrials.gov/study/NCT01403415) | Fase 1 | Fullført | 13 | Temsirolimus med reinduksjonsbehandling (inkl. pegaspargase) hos barn med residivert ALL |

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [35271306](https://pubmed.ncbi.nlm.nih.gov/35271306/) | 2022 | RCT | J Clin Oncol | COG AALL1231: bortezomib ved nydiagnostisert T-ALL og T-lymfom |
| [32813610](https://pubmed.ncbi.nlm.nih.gov/32813610/) | 2020 | RCT | J Clin Oncol | COG AALL0434: nelarabin ved nydiagnostisert T-ALL |
| [27114587](https://pubmed.ncbi.nlm.nih.gov/27114587/) | 2016 | RCT | J Clin Oncol | AALL0232: deksametason og høydose metotreksat bedrer utfall ved høyrisiko B-ALL |
| [31030380](https://pubmed.ncbi.nlm.nih.gov/31030380/) | 2019 | Oversikt | Drugs | Oversikt over pegaspargase ved ALL |
| [40109190](https://pubmed.ncbi.nlm.nih.gov/40109190/) | 2025 | Oversikt (ekspertpanel) | Haematologica | Konsensus om håndtering av bivirkninger av asparaginase/pegaspargase hos voksne |
| [37276451](https://pubmed.ncbi.nlm.nih.gov/37276451/) | 2023 | Kohortestudie | Blood Adv | GIMEMA LAL1913: pegaspargase i risikotilpasset program for voksne med ALL |
| [34228505](https://pubmed.ncbi.nlm.nih.gov/34228505/) | 2021 | Klinisk studie | J Clin Oncol | DFCI 11-001: effekt og toksisitet av pegaspargase og kalaspargase pegol hos barn |
| [40858769](https://pubmed.ncbi.nlm.nih.gov/40858769/) | 2025 | Kohortestudie | Ann Hematol | Tolerabilitet av pegaspargase hos pasienter ≥55 år |
| [42085640](https://pubmed.ncbi.nlm.nih.gov/42085640/) | 2026 | Kohortestudie | Blood Adv | Asparaginase-toksisitet under induksjon, rapport fra Children's Oncology Group |
| [27643446](https://pubmed.ncbi.nlm.nih.gov/27643446/) | 2017 | Oversikt | Leuk Lymphoma | Overfølsomhetsreaksjoner ved intravenøs versus intramuskulær pegaspargase |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003789 | Oncaspar | pegaspargase | Precursor Cell Lymphoblastic Leukemia-Lymphoma | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-pegaspargase-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Oncaspar (EMA-produktnummer EMEA/H/C/003789), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Oncaspar er indisert som en komponent i antineoplastisk kombinasjonsbehandling ved akutt lymfatisk leukemi (ALL) hos pediatriske pasienter fra fødsel til 18 år og hos voksne pasienter.

Kilde: [Oncaspar — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/oncaspar-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003789; preparatomtale oppdatert 16/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pegaspargase-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Enzymbasert antineoplastisk middel (asparaginase, pegylert); virker ved asparaginuttømming |
| Myelosuppresjonsrisiko | Lav som enkeltmiddel (asparaginase er kjent for lite hematologisk toksisitet), men kan forekomme i kombinasjonsregimer |
| Emetogenisitet | Lav |
| Overvåkingspunkter | Leverfunksjon (bilirubin, transaminaser), amylase/lipase, triglyserider, koagulasjonsparametere, tegn på overfølsomhet og trombose |
| Håndteringsbeskyttelse | Følg gjeldende retningslinjer for håndtering av cytostatika. Se preparatomtalen for detaljer. |

---

## Sikkerhetshensyn

Data om advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelige. Litteraturen peker likevel på følgende kjente toksisiteter som krever overvåking:

- **Hepatotoksisitet** (særlig hos ungdom, unge voksne og overvektige)
- **Pankreatitt**
- **Trombose**
- **Hypertriglyseridemi**
- **Overfølsomhetsreaksjoner**
- Økt forsiktighet hos voksne ≥55 år

**Legemiddelinteraksjoner:** 100 interaksjoner er registrert. Alle viste her har moderat alvorlighetsgrad, blant annet med:
- Kortikosteroider (hydrokortison, deksametason, betametason, triamcinolon, budesonid)
- Antidiabetika (metformin, akarbose, alogliptin, kanagliflozin, dapagliflozin, saksagliptin, albiglutid, dulaglutid, klorpropamid)
- Antibiotika (doksycyklin, tetracyklin, klaritromycin)
- Andre: acetylsalisylsyre, bupropion, kenodeoksykolsyre

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Gå videre med sikkerhetstiltak (Proceed with Guardrails)**

**Begrunnelse:**
- Pegaspargase er et etablert middel ved ALL, med fase 3-studier der det inngår i regimene. Prediksjonen er imidlertid bruk innenfor godkjent indikasjon, ikke ny repurposing, og effekten av pegaspargase alene er sammenblandet med kombinasjonsregimene.

**For å gå videre kreves følgende:**
- Innhente advarsler og kontraindikasjoner fra preparatomtalen (blokkerende datamangel)
- Innhente data om virkningsmekanisme fra DrugBank
- Avklare tilgjengelighet i Norge
- Plan for toksisitetsovervåking (lever, bukspyttkjertel, trombose, lipider, overfølsomhet), med særlig forsiktighet hos pasienter ≥55 år
- Slå sammen denne posten med den tilsvarende "akutt lymfoblastisk leukemi"-posten, siden begge beskriver samme sykdom

<!-- review:begin no-lic-20261106-pegaspargase-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklare tilgjengelighet i Norge, siden eneste godkjenning er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pegaspargase-2 -->

---

## Øvrige predikerte indikasjoner (kort oversikt)

| Predikert indikasjon | Score | Evidensnivå | Anbefaling | Kommentar |
|------|------|------|------|------|
| Lymfoid neoplasme | 0,9971 | L1 | Gå videre med sikkerhetstiltak | Bred kategori, i hovedsak ALL/LBL; svakere evidens for andre lymfoide neoplasmer, krever subtypevurdering |
| Hodgkin-lymfom | 0,9971 | L3 | Forskningsspørsmål | Koblede studier gjelder ALL; litteraturen gjelder i hovedsak ekstranodalt NK/T-cellelymfom, ikke Hodgkin. NK/T-cellelymfom kan vurderes som egen indikasjon |
| Blastfase kronisk myelogen leukemi, BCR-ABL1-positiv | 0,9961 | L5 | Forskningsspørsmål | Kun indirekte evidens via en ALL-studie |
| Follikulært lymfom | 0,9990 | L5 | Vent (Hold) | Kun modellprediksjon, ingen begrunnelse via asparaginavhengighet |
| Metylkobalamin-mangel type cblE | 0,9974 | L5 | Vent (Hold) | Sannsynlig modellartefakt uten plausibel mekanisme; bør ikke forfølges |

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-10-31 | Fjernet: «Merk: Markedsstatusen "kun avregistrert" bør kontrolleres med tanke på tilgjengelighet i regionen» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden eneste godkjenning er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Oncaspar lagt inn som sitat | Avsnitt med kilder lagt til | [Oncaspar — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/oncaspar-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

