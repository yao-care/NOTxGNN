---
layout: default
title: Avibactam
parent: Kun modellprediksjon (L5)
nav_order: 48
drugbank_id: DB09060
evidence_level: L5
indication_count: 4
monitor_inn: "AVIBACTAM"
predicted_indications: ["ureter tuberculosis", "urinary schistosomiasis", "hyperamylasemia", "polyclonal hyperviscosity syndrome"]
last_modified_at: 2026-11-24
description: "Avibactam: predikert ny indikasjon Ureter-tuberkulose (ureter tuberculosis) (evidensnivå L5). Opprinnelig indikasjon: Pneumonia, Bacterial"
---

# Avibactam
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Avibaktam: beta-laktamasehemmer → ureter-tuberkulose (ureter tuberculosis)
{: .text-alpha }

## Oppsummering

Avibaktam er en beta-laktamasehemmer som brukes sammen med et beta-laktam-antibiotikum ved bakterielle infeksjoner. Modellen TxGNN predikerer at legemidlet kan ha effekt ved **ureter-tuberkulose (ureter tuberculosis)**, med en prediksjonsscore på 0,9911. Det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** i de sammenstilte dataene som støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Pneumonia, Bacterial;Soft Tissue Infections;Pneumonia;Urinary Tract Infections;Gram-Negative Bacterial Infections; Gram-Negative Bacterial Infections;Urinary Tract Infections;Healthcare-Associated Pneumonia;Soft Tissue Infections |
| Predikert ny indikasjon | Ureter-tuberkulose (ureter tuberculosis) |
| TxGNN-prediksjonsscore | 0,9911 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Avvent (Hold) |

## Hvorfor er denne prediksjonen rimelig?

Avibaktam er en beta-laktamasehemmer uten egen antibakteriell aktivitet. Den beskytter partnerantibiotika, for eksempel ceftazidim, mot nedbryting av beta-laktamaser i klasse A, C og enkelte i klasse D. Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Avibactam (uoffisiell oversettelse): «Hemmer av bakteriell beta-laktamase TEM». Engelsk originaltekst: "Bacterial beta-lactamase TEM inhibitor" ([ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817), CC BY-SA 3.0; hentet 2026-12-01).

*Mycobacterium tuberculosis* produserer en kromosomal klasse A beta-laktamase (BlaC), som avibaktam kan hemme in vitro. Det finnes derfor noe prekliniske interesse for kombinasjoner av beta-laktam og hemmer ved tuberkulose. Urinveiene er også et plausibelt virkested, siden avibaktam skilles ut via nyrene.

Prediksjonen er imidlertid kun beregnet av en modell. Ingen studier eller litteratur underbygger den, og standard antituberkuløs behandling er fortsatt førstevalg. Det finnes ingen studie som direkte undersøker ureter-tuberkulose, og evidensnivået er derfor L5.

## Klinisk studieevidens

Det er foreløpig ingen relaterte kliniske studier registrert.

## Litteraturevidens

Det er foreløpig ingen relatert litteratur tilgjengelig.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004027 | Zavicefta | avibactam sodium; ceftazidime pentahydrate | Pneumonia, Bacterial; Soft Tissue Infections; Pneumonia; Urinary Tract Infections; Gram-Negative Bacterial In… | Gyldig |
| EMEA/H/C/006113 | Emblaveo | avibactam; aztreonam | Gram-Negative Bacterial Infections; Urinary Tract Infections; Healthcare-Associated Pneumonia; Soft Tissue In… | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Avvent (Hold)**

**Begrunnelse:**
Prediksjonen bygger kun på en beregningsmodell. Det finnes ingen kliniske studier eller litteratur som direkte undersøker ureter-tuberkulose, og avibaktam har ingen egen antibakteriell aktivitet. Standard antituberkuløs behandling er etablert.

**For å gå videre kreves følgende:**
- Prekliniske data på avibaktam i kombinasjon med et beta-laktam mot *M. tuberculosis* (BlaC-hemming)
- Detaljerte mekanismedata (MOA)
- Sikkerhetsdata fra pakningsvedlegg, inkludert advarsler og kontraindikasjoner
- Vurdering av klinisk relevans og behandlingsrasjonale i forhold til gjeldende tuberkulosebehandling

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

