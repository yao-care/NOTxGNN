---
layout: default
title: Ceftolozane
parent: Kun modellprediksjon (L5)
nav_order: 89
drugbank_id: DB09050
evidence_level: L5
indication_count: 10
monitor_inn: "Ceftolozane"
predicted_indications: ["gonococcal urethritis", "Ureaplasma urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "urogenital tuberculosis", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease"]
last_modified_at: 2026-11-24
description: "Ceftolozane: predikert ny indikasjon Gonokokk-uretritt (gonococcal urethritis) (evidensnivå L5). Opprinnelig indikasjon: Bacterial Infections"
---

# Ceftolozane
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

## Ceftolozane: cefalosporin mot gramnegative bakterier → Gonokokk-uretritt (gonococcal urethritis)
{: .text-alpha }

## Oppsummering i én setning

Ceftolozane er et cefalosporin-antibiotikum med virkning mot gramnegative bakterier, inkludert *Pseudomonas*.
TxGNN-modellen forutsier at det kan ha effekt mot **gonokokk-uretritt (gonococcal urethritis)**,
men det finnes **ingen kliniske studier** og **ingen publikasjoner** som direkte støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Bacterial Infections |
| Predikert ny indikasjon | Gonokokk-uretritt (gonococcal urethritis) |
| TxGNN-prediksjonsscore | 0,9989 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Ceftolozane (uoffisiell oversettelse): «Hemmer av bakterielt penicillinbindende protein». Engelsk originaltekst: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250), CC BY-SA 3.0; hentet 2026-12-01). Ceftolozane er et cefalosporin, og slike legemidler hemmer vanligvis oppbyggingen av bakteriens cellevegg. Ceftolozane har særlig aktivitet mot gramnegative bakterier, og gonokokk-uretritt er en bakteriell infeksjon. Dermed finnes en generell antibakteriell begrunnelse på klassenivå.

Begrunnelsen er likevel svak. Ceftolozane er ikke et etablert middel mot *Neisseria gonorrhoeae*, og andre cefalosporiner, for eksempel ceftriaxon, er standardvalget. Den svært høye scoren (0,9989) er en ren modellprediksjon og er ikke bekreftet av noen studier.

## Kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig finnes ingen relatert litteratur.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003772 | Zerbaxa | ceftolozane sulfate; tazobactam sodium | Bacterial Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (11 registrerte interaksjoner, alle med moderat alvorlighetsgrad):
- Aminoglykosider: kanamycin, neomycin, streptomycin, amikacin (inkludert liposomal form) og gentamicin
- Blodfortynnende midler: dikumarol og warfarin
- Andre: kloramfenikol, etinyløstradiol og mykofenolsyre

For øvrig sikkerhetsinformasjon, se preparatomtalen (pakningsvedlegget).

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore uten kliniske studier eller litteratur som direkte undersøker gonokokk-uretritt, og evidensnivået er derfor L5. Ceftolozane er heller ikke et etablert middel mot *N. gonorrhoeae*, der andre cefalosporiner er standard.

**For å gå videre kreves:**
- Data om virkningsmekanisme (MOA)
- *In vitro*-følsomhetsdata for ceftolozane mot *N. gonorrhoeae*
- Preparatomtale med advarsler og kontraindikasjoner
- Prekliniske eller kliniske studier som direkte undersøker gonokokk-uretritt

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

