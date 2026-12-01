---
layout: default
title: Simvastatin
parent: Kun modellprediksjon (L5)
nav_order: 385
evidence_level: L5
indication_count: 5
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Simvastatin: predikert ny indikasjon Hjernestamme-infarkt (brain stem infarction) (evidensnivå L5). Opprinnelig indikasjon: Dyslipidemi"
---

# Simvastatin
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **5** stk.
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

## Simvastatin: HMG-CoA-reduktasehemmer → hjernestamme-infarkt (brain stem infarction)
{: .text-alpha }

## Oppsummering

Simvastatin er et kolesterolsenkende legemiddel (statin) som i de lokale lisensene er godkjent for dyslipidemi. TxGNN-modellen forutsier at det kan ha effekt ved **hjernestamme-infarkt (brain stem infarction)**. Det finnes **ingen kliniske studier** og **én publikasjon** i dataene som er samlet for denne rapporten, og denne publikasjonen gjelder ikke simvastatin. Prediksjonen er derfor kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Dyslipidemi |
| Predikert ny indikasjon | Hjernestamme-infarkt (brain stem infarction) |
| TxGNN-prediksjonsscore | 0,9941 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Simvastatin (uoffisiell oversettelse): «Simvastatin er et prodrug og hydrolyseres etter administrering til sin aktive β-hydroksysyreform, simvastatinsyre. Simvastatinsyre og dens metabolitter er hemmere av HMG-CoA-reduktase, det hastighetsbegrensende enzymet som omdanner HMG-CoA til mevalonat, en forløper for kolesterol.» Engelsk originaltekst: "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), versjon av 2025-03-28; hentet 2026-11-19). Simvastatin tilhører statinene, som hemmer HMG-CoA-reduktase og senker kolesterol. Effekten ved dyslipidemi er etablert.

Statiner antas å ha pleiotrope nevrobeskyttende effekter, som antiinflammatoriske virkninger, bedret endotelfunksjon og plakkstabilisering. Mekanismen kan derfor teoretisk være relevant ved hjerneinfarkt. Dette er imidlertid en hypotese: den høye modellscoren er kun en prediksjon, og ingen av de hentede studiene undersøker simvastatin ved hjernestamme-infarkt.

---

## Kliniske studier

Det er for øyeblikket ingen relaterte kliniske studier registrert for denne indikasjonen.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [27465579](https://pubmed.ncbi.nlm.nih.gov/27465579/) | 2016 | Prekliniske/andre | Journal of translational medicine | Natriumferulat og n-butylidenftalid kombinert med benmargsstromaceller bedret angiogenese og nevrogenese etter fokal cerebral iskemi hos rotter. Gjelder ikke simvastatin. |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002559 | Cholib | fenofibrate; simvastatin | Dyslipidemias | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (utvalg av de viktigste fra interaksjonsdataene):
- **Alvorlig (Major):** amiodaron, amlodipin, fenofibrat
- **Moderat:** blant annet nifedipin, paklitaksel, omeprazol, zidovudin, aprepitant og etanol

Se preparatomtalen for øvrig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore. Det finnes ingen kliniske studier, og den eneste publikasjonen undersøker ikke simvastatin. Evidensnivået er derfor L5.

**For å gå videre kreves følgende:**
- Studier som direkte undersøker simvastatin ved hjernestamme-infarkt
- Data om virkningsmekanisme (MOA)
- Preparatomtale med advarsler og kontraindikasjoner for en sikkerhetsvurdering

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

