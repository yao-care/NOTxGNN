---
layout: default
title: Ganirelix Acetate
parent: Kun modellprediksjon (L5)
nav_order: 220
evidence_level: L5
indication_count: 10
drugbank_id: DB06785
monitor_inn: "Ganirelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial male-limited precocious puberty", "persistent fetal circulation syndrome", "aromatase excess syndrome", "centra precocious puberty 1", "familial isolated trichomegaly"]
last_modified_at: 2026-12-22
description: "Ganirelix Acetate: predikert ny indikasjon Hypertrikose (hypertrichosis (disease)) (evidensnivå L5). Opprinnelig indikasjon: Reproductive Techniques, Assisted"
---

# Ganirelix Acetate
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

## Ganirelix Acetate: Hypertrikose (hypertrichosis (disease))
{: .text-alpha }

## Oppsummering i én setning

Ganirelix er en GnRH-reseptorantagonist som brukes innen assistert befruktning. TxGNN-modellen forutsier at legemidlet kan ha effekt ved **hypertrikose (hypertrichosis)**, men i de data som er sammenstilt for denne rapporten finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Reproductive Techniques, Assisted;Ovulation Induction;Infertility, Female |
| Predikert ny indikasjon | Hypertrikose (hypertrichosis (disease)) |
| TxGNN-prediksjonsscore | 0.9998 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Clinical Pharmacology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ganirelix Acetate (uoffisiell oversettelse): «Den pulsatile frisettingen av GnRH stimulerer syntesen og sekresjonen av luteiniserende hormon (LH) og follikkelstimulerende hormon (FSH). Frekvensen av LH-pulser i midtre og sene follikkelfase er omtrent 1 puls per time. […] Ganirelixacetat virker ved kompetitivt å blokkere GnRH-reseptorene på de gonadotrope cellene i hypofysen og den påfølgende transduksjonsveien.» Engelsk originaltekst: "The pulsatile release of GnRH stimulates the synthesis and secretion of luteinizing hormone (LH) and follicle-stimulating hormone (FSH). The frequency of LH pulses in the mid and late follicular phase is approximately 1 pulse per hour. […] Ganirelix acetate acts by competitively blocking the GnRH receptors on the pituitary gonadotroph and subsequent transduction pathway." ([DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1), versjon av 2026-10-16; hentet 2026-12-21). Ganirelix er kjent som en GnRH-reseptorantagonist som hemmer utskillelsen av LH og FSH og dermed nedstrømsproduksjonen av androgener i kjønnskjertlene.

Koblingen til hypertrikose er svak. Hypertrikose er generelt ikke androgendrevet, i motsetning til hirsutisme, og en GnRH-antagonist har derfor ingen etablert mekanistisk forbindelse til tilstanden. Den høye prediksjonsscoren gjenspeiler trolig nærhet i modellens nettverk snarere enn dokumentert biologi. Prediksjonen må derfor regnes som hypotese uten klinisk støtte.

## Klinisk evidens

Foreløpig ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig ingen relatert litteratur tilgjengelig.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000274 | Orgalutran | ganirelix | Reproductive Techniques, Assisted; Ovulation Induction; Infertility, Female | Gyldig |
| EMEA/H/C/005641 | Ganirelix Gedeon Richter | ganirelix acetate | Reproductive Techniques, Assisted; Ovulation Induction; Infertility, Female | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore uten kliniske studier eller litteratur, og den mekanistiske koblingen mellom GnRH-antagonisme og hypertrikose er svak. Evidensnivået er L5.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Sikkerhetsinformasjon (advarsler og kontraindikasjoner) fra pakningsvedlegget
- Prekliniske eller kliniske data som direkte studerer hypertrikose
- En vurdering av om en hormonelt basert tilnærming i det hele tatt er biologisk relevant for en ikke-androgendrevet tilstand

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

