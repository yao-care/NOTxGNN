---
layout: default
title: Cobicistat
parent: Kun modellprediksjon (L5)
nav_order: 103
evidence_level: L5
indication_count: 3
monitor_inn: "COBICISTAT"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Cobicistat: predikert ny indikasjon Simianimmunsviktvirus-infeksjon (simian immunodeficiency virus infection) (evidensnivå L5). Opprinnelig indikasjon: HIV Infections"
---

# Cobicistat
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

## Kobicistat: CYP3A-hemmer og farmakokinetisk forsterker → simianimmunsviktvirus-infeksjon (simian immunodeficiency virus infection)
{: .text-alpha }

## Oppsummering i én setning

Kobicistat er en farmakokinetisk forsterker som brukes sammen med antivirale legemidler mot hiv.
TxGNN-modellen forutsier at den kan være aktuell ved **simianimmunsviktvirus-infeksjon (simian immunodeficiency virus infection)**, men det finnes **0 kliniske studier** og **0 publikasjoner** i de samlede dataene som støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | HIV Infections |
| Foreslått ny indikasjon | Simianimmunsviktvirus-infeksjon (simian immunodeficiency virus infection) |
| TxGNN-prediksjonsscore | 0,9992 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 6 av 6) |
| Antall godkjenninger | 6 (gyldige: 6) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Cobicistat (uoffisiell oversettelse): «Kobicistat er en mekanismebasert hemmer av cytokrom P450 3A (CYP3A). Kobicistats hemming av CYP3A-mediert metabolisme øker den systemiske eksponeringen for CYP3A-substratene atazanavir og darunavir.» Engelsk originaltekst: "Cobicistat is a mechanism-based inhibitor of cytochrome P450 3A (CYP3A). Inhibition of CYP3A-mediated metabolism by cobicistat increases the systemic exposure of CYP3A substrates atazanavir and darunavir." ([DailyMed: Tybost (cobicistat) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3784c35c-e87f-410c-900b-8fd6313c6010), versjon av 2026-02-10; hentet 2026-11-19). Kobicistat er kjent som en mekanismebasert hemmer av CYP3A og har ingen egen antiviral aktivitet. Den brukes til å øke eksponeringen for et partnerlegemiddel mot hiv.

SIV-infeksjon hos ikke-menneskelige primater er en veterinær og prekliniske modell for hiv, begge er lentivirus. Den høye scoren gjenspeiler trolig nærhet til hiv i modellens nettverk, snarere enn en ny terapeutisk mekanisme. All bruk ville i så fall være som forsterker for et ledsagende antiretroviralt middel. Dette er en modellorganisme-sykdom og ikke et reelt repurposing-mål for mennesker.

## Klinisk studieevidens

Foreløpig er ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig finnes ingen relatert litteratur.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002572 | Tybost | cobicistat | HIV Infections | Gyldig |
| EMEA/H/C/002574 | Stribild | elvitegravir; cobicistat; emtricitabine; tenofovir disoproxil fumarate | HIV Infections | Gyldig |
| EMEA/H/C/002819 | Rezolsta | darunavir; cobicistat | HIV Infections | Gyldig |
| EMEA/H/C/003904 | Evotaz | cobicistat; atazanavir | HIV Infections | Gyldig |
| EMEA/H/C/004042 | Genvoya | elvitegravir; cobicistat; emtricitabine; tenofovir alafenamide | HIV Infections | Gyldig |
| EMEA/H/C/004391 | Symtuza | darunavir; cobicistat; emtricitabine; tenofovir alafenamide | HIV Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: 100 interaksjoner er registrert. Blant de viktigste (alvorlig nivå) er loperamid, triamcinolon, cisaprid og budesonid. Flere moderate interaksjoner er også registrert, blant annet med hydrokortison, aprepitant, betametason, deksametason, klaritromycin, repaglinid og metoklopramid.

Se pakningsvedlegget for øvrig sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore uten støtte fra kliniske studier eller litteratur. Sykdommen er en primatmodell for hiv, og kobicistat har ingen egen antiviral effekt, så den høye scoren er trolig et nettverksartefakt.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA)
- Sikkerhetsopplysninger fra preparatomtale (advarsler og kontraindikasjoner)
- Prekliniske eller publiserte studier som direkte omhandler SIV-infeksjon
- Avklaring av om en veterinær eller modellbasert indikasjon er relevant for en humanmedisinsk repurposing-strategi

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Tybost (cobicistat) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3784c35c-e87f-410c-900b-8fd6313c6010) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

