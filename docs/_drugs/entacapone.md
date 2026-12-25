---
layout: default
title: Entacapone
parent: Kun modellprediksjon (L5)
nav_order: 152
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Entacapone: predikert ny indikasjon PLA2G6-assosiert nevrodegenerasjon (evidensnivå L5). Opprinnelig indikasjon: Parkinsons sykdom"
monitor_inn: "ENTACAPONE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
---

# Entacapone
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **10** stk.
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

## Entakapon: Fra Parkinsons sykdom til PLA2G6-assosiert nevrodegenerasjon
{: .text-alpha }

## Sammendrag

Entakapon er en COMT-hemmer som brukes sammen med levodopa ved behandling av Parkinsons sykdom.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **PLA2G6-assosiert nevrodegenerasjon**, men
det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne prediksjonen i de innsamlede dataene.
Prediksjonen er derfor kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Parkinsons sykdom |
| Predikert ny indikasjon | PLA2G6-assosiert nevrodegenerasjon |
| TxGNN-prediksjonsscore | 0,9976 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 5 av 7) |
| Antall godkjenninger | 7 (gyldige: 5) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Entacapone (uoffisiell oversettelse): «Entakapon er en selektiv og reversibel hemmer av COMT. Hos pattedyr er COMT fordelt i ulike organer, med høyest aktivitet i lever og nyre. COMT forekommer også i hjerte, lunge, glatt muskulatur og skjelettmuskulatur, tarmkanalen, reproduksjonsorganer, ulike kjertler, fettvev, hud, blodceller og nevronalt vev, særlig i gliaceller.» Engelsk originaltekst: "Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells." ([DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd), versjon av 2026-02-16; hentet 2026-11-19). Entakapon er kjent som en COMT-hemmer som forlenger virkningen av levodopa, og effekten ved Parkinsons sykdom er godkjent.

PLA2G6-assosiert nevrodegenerasjon omfatter infantil nevroaksonal dystrofi og PLA2G6-relatert dystoni-parkinsonisme. Disse tilstandene har felles trekk med Parkinsons sykdom, blant annet dopaminerg og alfa-synuklein-patologi. Det er derfor teoretisk mulig at entakapon som tillegg til levodopa kan lindre parkinsonlignende symptomer.

Dette er imidlertid kun en hypotese. Den høye TxGNN-scoren (0,9976) er en modellprediksjon og ikke klinisk evidens.

### Andre predikerte indikasjoner (kort oversikt)

Data er også samlet for ni andre predikerte indikasjoner. Alle har evidensnivå L4 eller L5:

| Rangering | Predikert indikasjon | Score | Evidensnivå | Vurdering |
|------|------|------|------|------|
| 2 | Rasmussens subakutte encefalitt | 0,9973 | L5 | Ingen plausibel mekanistisk kobling |
| 3 | Myelitt | 0,9963 | L5 | Ingen mekanistisk begrunnelse |
| 4 | Juvenil paralysis agitans (Hunt) | 0,9960 | L5 | Plausibel, men i hovedsak en gjentakelse av opprinnelig indikasjon; ingen data for barn/unge |
| 5 | Transaldolase-mangel | 0,9943 | L5 | Ingen kobling; leversikkerhet tilsier forsiktighet |
| 6 | Letal infantil mitokondriell myopati | 0,9928 | L5 | Spekulativ, kan være skadelig |
| 7 | Lewy body-demens | 0,9925 | L5 | Plausibel mekanisme, kun indirekte prekliniske data |
| 8 | Fruktose-1,6-bisfosfatase-mangel | 0,9922 | L5 | Ingen kobling |
| 9 | Polymikrogyri med cerebellær hypoplasi og artrogrypose | 0,9906 | L5 | Ingen plausibel rolle |
| 10 | Progressiv supranukleær parese–kortikobasalt syndrom | 0,9904 | L5 | Svak begrunnelse; dårlig levodopa-respons begrenser nytte |

---

## Klinisk studieevidens

For den fremste prediksjonen (PLA2G6-assosiert nevrodegenerasjon) er det for tiden ingen relaterte kliniske studier registrert.

For to andre predikerte indikasjoner finnes studier med perifer relevans (ingen evaluerer entakapon som behandling):

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn | Indikasjon |
|---------|------|------|------|---------|------|
| [NCT04246437](https://clinicaltrials.gov/study/NCT04246437) | Fase 1 | Rekrutterer | 40 | [18F]F-DOPA-bildediagnostikk ved autonom svikt; ikke en terapeutisk studie av entakapon | Lewy body-demens |
| [NCT02994719](https://clinicaltrials.gov/study/NCT02994719) | Ikke angitt | Aktiv, ikke rekrutterende | 120 | Ikke-intervensjonell ganganalyse ved nevrologiske sykdommer, særlig parkinsonisme | PSP–kortikobasalt syndrom |

---

## Litteraturevidens

For den fremste prediksjonen foreligger det for tiden ingen relevant litteratur.

For Lewy body-demens (rangering 7) finnes to prekliniske arbeider:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [23913715](https://pubmed.ncbi.nlm.nih.gov/23913715/) | 2013 | In vitro-studie | Journal of Neuroscience Research | Undersøkte effekten av antiparkinsonmidler på dannelse av β-amyloid- og α-synuklein-oligomerer; indirekte prekliniske holdepunkter |
| [39259788](https://pubmed.ncbi.nlm.nih.gov/39259788/) | 2024 | Preklinisk (iPSC-organoidmodell) | Science Advances | Modellering av Lewy body-sykdom med SNCA-triplikasjon og identifisering av terapeutiske legemidler; tester ikke entakapon direkte |

---

## Markedsinformasjon for Norge

Dosisform er ikke oppgitt i dataene.

<!-- review:begin no-lic-20261106-entacapone-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Alle de syv registrerte godkjenningene er annullert. Dosisform er ikke oppgitt i dataene.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-entacapone-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000171 | Comtan | entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/000511 | Stalevo | levodopa; carbidopa; entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/002075 | Entacapone Teva | entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/002441 | Levodopa/Carbidopa/Entacapone Orion | levodopa; carbidopa; entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/002785 | Corbilta (previously Levodopa/Carbidopa/Entacapone Sandoz) | levodopa; carbidopa; entacapone | Parkinson Disease | Gyldig |
| EMEA/H/C/000170 | Comtess | entacapone | Parkinson Disease | Trukket tilbake |
| EMEA/H/C/002440 | Entacapone Orion | entacapone | Parkinson Disease | Trukket tilbake |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-entacapone-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Comtan (EMA-produktnummer EMEA/H/C/000171), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Entakapon er indisert som adjuvans til levodopa/benserazid eller levodopa/karbidopa hos voksne pasienter med Parkinsons sykdom og motoriske ”end-of-dose”-fluktuasjoner, som ikke kan stabiliseres med disse kombinasjonene.

Kilde: [Comtan — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/comtan-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000171; preparatomtale oppdatert 07/05/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-entacapone-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf (ikke preparatomtale):** TxGNN-kunnskapsgrafen (PrimeKG) knytter entakapon til kontraindikasjoner ved blant annet ortostatisk hypotensjon, multisystematrofi, legemiddelindusert dyskinesi, epilepsi, psykotiske lidelser, lever- og nyresykdom, magesår/ulcus, åpenvinklet og trangvinklet glaukom, diabetes og diabetisk ketoacidose, hjerteinfarkt og hjerteledningsforstyrrelser, plutselig hjertestans, melanom, hemoglobinopati og diaré. Dette er grafbaserte koblinger og ikke etiketttekst.
- **Legemiddelinteraksjoner:** 82 interaksjoner er funnet. Blant de som er vist, er følgende klassifisert som moderate: epinefrin (inkludert oftalmisk og topisk), morfin (inkludert liposomal), dronabinol, opium, nabilon, metoklopramid og jern. Flere andre (bl.a. pantoprazol, omeprazol, lansoprazol, metformin, doksycyklin, atropin, laktulose, prednison, simvastatin og kaliumklorid) har ukjent alvorlighetsgrad.

Se preparatomtalen for fullstendig informasjon om advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den fremste prediksjonen er basert utelukkende på en modellscore uten støtte fra kliniske studier eller litteratur (evidensnivå L5). I tillegg er entakapon markedsført i Norge, med 5 gyldige godkjenninger av 7. Ingen av de ti predikerte indikasjonene har klinisk evidens for entakapon; Lewy body-demens og PSP–kortikobasalt syndrom (L4) er best egnet som forskningsspørsmål.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Sikkerhetsopplysninger fra preparatomtale (advarsler og kontraindikasjoner)
- Prekliniske eller kliniske data for entakapon ved PLA2G6-assosiert nevrodegenerasjon
- Avklaring av regulatorisk situasjon
- Vurdering av sikkerhet og effekt hos barn og unge dersom juvenile former skal vurderes

<!-- review:begin no-lic-20261106-entacapone-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk situasjon, siden alle norske godkjenninger er annullert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-entacapone-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Alle de syv registrerte godkjenningene er annullert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden alle norske godkjenninger er annullert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Comtan lagt inn som sitat | Avsnitt med kilder lagt til | [Comtan — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/comtan-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

