---
layout: default
title: Indacaterol Acetate
parent: Kun modellprediksjon (L5)
nav_order: 254
evidence_level: L5
indication_count: 10
drugbank_id: DB05039
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-12-22
description: "Indacaterol Acetate: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis) (evidensnivå L5)."
---

# Indacaterol Acetate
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

## Indacaterol Acetate: Nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Oppsummering

Indakaterolacetat er en inhalert, ultralangtidsvirkende beta-2-agonist som gir avslapning av glatt muskulatur i luftveiene.
TxGNN-modellen predikerer at stoffet kan ha effekt ved **nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis)**.
Dataene som er satt sammen for denne rapporten inneholder **0 kliniske studier** og **0 publikasjoner** som studerer denne sykdommen direkte. Prediksjonen er derfor kun modellbasert, og det mekanistiske resonnementet taler snarere mot nytte.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Pulmonary Disease, Chronic Obstructive |
| Predikert ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese (nephrogenic syndrome of inappropriate antidiuresis) |
| TxGNN-prediksjonsscore | 0.9954 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 8 av 10) |
| Antall godkjenninger | 10 (gyldige: 8) |
| Anbefalt beslutning | Avvent |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Indacaterol Acetate (uoffisiell oversettelse): «Beta-2-adrenerg reseptoragonist». Engelsk originaltekst: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; hentet 2026-12-21). Indakaterol er imidlertid kjent som en langtidsvirkende beta-2-agonist. Den aktiverer beta-2-reseptorer, noe som øker intracellulært cAMP via Gs-proteinet.

Nefrogent syndrom med uhensiktsmessig antidiurese skyldes funksjonsøkende mutasjoner i vasopressin V2-reseptoren (AVPR2). Denne reseptoren signalerer også via Gs/cAMP. Det finnes altså en felles signalvei, og det kan forklare hvorfor modellen knytter stoffet til sykdommen.

Beta-2-agonisme forventes imidlertid å øke cAMP og kan i teorien forverre vannretensjon, ikke redusere den. Koblingen støtter dermed ikke forventet nytte. Den høye scoren gjenspeiler mest sannsynlig nærhet i modellens nettverk, ikke dokumentert terapeutisk relevans.

## Kliniske studier

Foreløpig ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig ingen relatert litteratur tilgjengelig.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001114 | Onbrez Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/002679 | Ultibro Breezhaler | indacaterol; glycopyrronium bromide | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/003755 | Xoterna Breezhaler | indacaterol; glycopyrronium bromide | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/003875 | Ulunar Breezhaler | glycopyrronium bromide; indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Gyldig |
| EMEA/H/C/005061 | Enerzair Breezhaler | indacaterol; glycopyrronium bromide; mometasone | Asthma | Gyldig |
| EMEA/H/C/005067 | Atectura Breezhaler | indacaterol acetate; mometasone furoate | Asthma | Gyldig |
| EMEA/H/C/005516 | Bemrist Breezhaler | indacaterol; mometasone furoate | Asthma | Gyldig |
| EMEA/H/C/005518 | Zimbus Breezhaler | glycopyrronium bromide; Indacaterol (acetate); mometasone furoate | Asthma | Gyldig |
| EMEA/H/C/001210 | Oslif Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Trukket tilbake |
| EMEA/H/C/001211 | Hirobriz Breezhaler | indacaterol maleate | Pulmonary Disease, Chronic Obstructive | Trukket tilbake |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se preparatomtalen for sikkerhetsinformasjon. Det er ikke registrert advarsler, kontraindikasjoner eller legemiddelinteraksjoner i datagrunnlaget.

## Konklusjon og neste steg

**Beslutning: Avvent**

**Begrunnelse:**
- Prediksjonen er kun modellbasert (evidensnivå L5), uten kliniske studier eller publikasjoner som studerer sykdommen direkte.
- Den felles Gs/cAMP-signalveien tyder på at beta-2-agonisme kan forverre, ikke lindre, tilstanden.

**For å gå videre kreves:**
- Detaljerte mekanismedata (MOA) for indakaterol.
- Gjennomgang av preparatomtalens advarsler og kontraindikasjoner.
- Prekliniske eller mekanistiske data som viser om beta-2-agonisme påvirker vannreabsorpsjon via AVPR2-signalveien.
- Litteratursøk etter kasuistikker eller studier som direkte omhandler sykdommen.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

