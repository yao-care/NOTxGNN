---
layout: default
title: Fentanyl Citrate
parent: Kun modellprediksjon (L5)
nav_order: 207
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-22
description: "Fentanyl Citrate: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis) (evidensnivå L5). Opprinnelig indikasjon: Pain"
---

# Fentanyl Citrate
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **2** stk.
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

## Fentanyl Citrate: Nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Oppsummering i én setning

Fentanylcitrat er en kraftig μ-opioidreseptoragonist som er godkjent i Norge i flere produkter. TxGNN-modellen predikerer at legemidlet kan være aktuelt for **nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis)**, men det finnes **ingen kliniske studier og ingen publikasjoner** i de samlede dataene som støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Pain;Cancer |
| Predikert ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN-prediksjonsscore | 0.9946 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 3 av 3) |
| Antall godkjenninger | 3 (gyldige: 3) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Fentanyl Citrate (uoffisiell oversettelse): «Fentanylsitrat injeksjonsvæske er en opioidagonist, hvis viktigste virkninger av terapeutisk verdi er analgesi og sedasjon.» Engelsk originaltekst: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), versjon av 2026-10-23; hentet 2026-12-21). Fentanyl er kjent som en μ-opioidreseptoragonist, men denne informasjonen er ikke dokumentert i dataene for denne rapporten.

Nefrogent syndrom med uhensiktsmessig antidiurese skyldes aktiverende mutasjoner i vasopressin V2-reseptoren (AVPR2) eller i GNAS-relatert signalering, som gir antidiurese til tross for undertrykt vasopressin. Det finnes ingen klinisk støttet mekanistisk kobling til fentanyl. Opioider kan påvirke vasopressinfrigjøring sentralt og kan bidra til SIADH-lignende effekter, men dette vil forverre snarere enn behandle vannretensjon. Det adresserer heller ikke den konstitutive aktiveringen av V2-reseptoren i nyrene som ligger til grunn for sykdommen. Retningen på en eventuell opioideffekt på antidiurese framstår dermed som ugunstig.

Den høye prediksjonsscoren (0,9946) er et rent modellresultat uten støtte i studier, litteratur eller en plausibel farmakologisk begrunnelse.

## Klinisk studiedokumentasjon

Foreløpig er ingen relaterte kliniske studier registrert.

## Litteraturdokumentasjon

Foreløpig finnes ingen relatert litteratur.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000833 | Effentora | fentanyl | Pain; Cancer | Gyldig |
| EMEA/H/C/000959 | Instanyl | Fentanyl citrate | Pain; Cancer | Gyldig |
| EMEA/H/C/001164 | PecFent | fentanyl | Pain; Cancer | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore (evidensnivå L5), uten kliniske studier eller litteratur, og den farmakologiske retningen (opioiders potensielle forverring av antidiurese) er ugunstig.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Pakningsvedlegg med advarsler og kontraindikasjoner fra legemiddelmyndighetene (blokkerende datamangel for sikkerhetsscreening)
- Prekliniske eller mekanistiske studier som kan vise en plausibel effekt på V2-reseptorsignalering
- Vurdering av om en så potent opioid med risiko for avhengighet og respirasjonsdepresjon i det hele tatt er egnet for denne tilstanden

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

