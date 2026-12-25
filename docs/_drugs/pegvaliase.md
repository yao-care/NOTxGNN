---
layout: default
title: Pegvaliase
parent: Kun modellprediksjon (L5)
nav_order: 317
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Pegvaliase: predikert ny indikasjon Diabetisk retinopati (evidensnivå L5). Opprinnelig indikasjon: Fenylketonuri"
monitor_inn: "PEGVALIASE"
predicted_indications: ["diabetic retinopathy", "severe nonproliferative diabetic retinopathy", "diabetic cataract"]
---

# Pegvaliase
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **3** stk.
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

## Pegvaliase: Fra fenylketonuri til diabetisk retinopati
{: .text-alpha }

## Oppsummering

Pegvaliase er et PEGylert enzym (fenylalaninammoniakklyase) som opprinnelig brukes til behandling av fenylketonuri.
TxGNN-modellen predikerer at legemidlet kan ha effekt på **diabetisk retinopati**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er rent beregningsbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Fenylketonuri |
| Predikert ny indikasjon | Diabetisk retinopati |
| TxGNN-prediksjonsscore | 0,9917 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pegvaliase (uoffisiell oversettelse): «Pegvaliase-pqpz er et PEGylert fenylalanin-ammoniakklyase (PAL)-enzym som omdanner fenylalanin til ammoniakk og trans -kanelsyre. Det erstatter den manglende enzymaktiviteten til fenylalaninhydroksylase (PAH) hos pasienter med PKU og reduserer konsentrasjonen av fenylalanin i blodet.» Engelsk originaltekst: "Pegvaliase-pqpz is a PEGylated phenylalanine ammonia lyase (PAL) enzyme that converts phenylalanine to ammonia and trans -cinnamic acid. It substitutes for the deficient phenylalanine hydroxylase (PAH) enzyme activity in patients with PKU and reduces blood phenylalanine concentrations." ([DailyMed: Palynziq (pegvaliase-pqpz) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dba844a-db02-44f8-8593-ce497ed9406c), versjon av 2026-03-02; hentet 2026-11-19). Pegvaliase er kjent som et PEGylert fenylalaninammoniakklyase-enzym som bryter ned fenylalanin, og effekten ved fenylketonuri er etablert.

Det finnes ingen kjent sammenheng mellom senking av fenylalanin og den vaskulære og nevrodegenerative patologien ved diabetisk retinopati. Den høye TxGNN-scoren (0,9917) er en beregningsmessig prediksjon og er ikke støttet av kliniske studier eller litteratur. Likheten mellom opprinnelig og ny indikasjon er ikke vurdert.

To andre prediksjoner har tilsvarende svak støtte:
- **Alvorlig ikke-proliferativ diabetisk retinopati** (score 0,9916): et mer alvorlig stadium av samme sykdom, og trolig overlappende med hovedprediksjonen snarere enn uavhengig evidens.
- **Diabetisk katarakt** (score 0,9911): hovedsakelig drevet av polyolveien og oksidativt stress i linsen ved hyperglykemi, som ikke har noen åpenbar kobling til nedbrytning av fenylalanin.

---

## Kliniske studier

Foreløpig er ingen relevante kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relevant litteratur tilgjengelig.

<!-- review:begin no-lic-20261106-pegvaliase-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Tillatelsen er registrert som avregistrert (BioMarin International Limited).» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pegvaliase-1 -->

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004744 | Palynziq | pegvaliase | Phenylketonurias | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-pegvaliase-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Palynziq (EMA-produktnummer EMEA/H/C/004744), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Palynziq er indisert for behandlingen av pasienter med fenylketonuri (PKU) som er 12 år og eldre, som har utilstrekkelig kontroll over fenylalaninnivået i blodet (fenylalaninnivå i blodet over 600 mikromol/l) til tross for tidligere behandling med tilgjengelige behandlingsalternativer.

Kilde: [Palynziq — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/palynziq-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004744; preparatomtale oppdatert 25/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pegvaliase-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (16 interaksjoner av moderat alvorlighetsgrad):

- Antihemofilifaktor (human, rekombinant)
- Koagulasjonsfaktor IX (human)
- Certolizumab pegol
- Pegaptanib (oftalmisk)
- Pegloticase
- Liposomalt doksorubicin
- Medroksyprogesteronacetat
- Naloxegol
- Pegademase
- Pegaspargase
- Pegfilgrastim
- Peginesatid
- Peginterferon alfa-2a
- Peginterferon alfa-2b
- Peginterferon beta-1a
- Pegvisomant

Se preparatomtalen for øvrig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun modellbasert (L5), uten kliniske studier eller litteratur, og uten noen kjent mekanistisk kobling mellom fenylalaninnedbrytning og diabetisk retinopati.

<!-- review:begin no-lic-20261106-pegvaliase-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen er kun modellbasert (L5), uten kliniske studier eller litteratur, og uten noen kjent mekanistisk kobling mellom fenylalaninnedbrytning og diabetisk retinopati. I tillegg er legemidlet ikke lenger markedsført i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pegvaliase-2 -->

**For å gå videre kreves følgende:**
- Informasjon om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner fra DMP, slik at sikkerhetsscreening kan gjennomføres
- Prekliniske eller mekanistiske studier som viser en plausibel kobling til diabetisk retinopati
- Avklaring av administrasjonsvei og hensiktsmessighet for øyesykdom
- Avklaring av legemidlets regulatoriske status i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Tillatelsen er registrert som avregistrert (BioMarin International Limited)» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «I tillegg er legemidlet ikke lenger markedsført i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Palynziq (pegvaliase-pqpz) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6dba844a-db02-44f8-8593-ce497ed9406c) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Palynziq lagt inn som sitat | Avsnitt med kilder lagt til | [Palynziq — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/palynziq-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

