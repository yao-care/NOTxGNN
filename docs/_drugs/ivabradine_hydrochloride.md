---
layout: default
title: Ivabradine Hydrochloride
parent: Kun modellprediksjon (L5)
nav_order: 268
evidence_level: L5
indication_count: 6
drugbank_id: DB09083
monitor_inn: "Ivabradine"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-22
description: "Ivabradine Hydrochloride: predikert ny indikasjon Hypertrikose (hypertrichosis (disease)) (evidensnivå L5). Opprinnelig indikasjon: Angina Pectoris"
---

# Ivabradine Hydrochloride
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **6** stk.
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

## Ivabradine Hydrochloride: Hypertrikose (hypertrichosis (disease))
{: .text-alpha }

## Oppsummering

Ivabradin er en hjertefrekvenssenkende legemiddelsubstans som hemmer If-strømmen i sinusknuten (HCN-kanaler).
TxGNN-modellen predikerer at den kan være aktuell for **hypertrikose (hypertrichosis)**,
men i de data som er sammenstilt for denne rapporten finnes det **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Angina Pectoris;Heart Failure |
| Predikert ny indikasjon | Hypertrikose (hypertrichosis (disease)) |
| TxGNN-prediksjonsscore | 0.9979 |
| Evidensnivå | L5 |
| Status på markedet i Norge | Markedsført (gyldige tillatelser: 5 av 5) |
| Antall godkjenninger | 5 (gyldige: 5) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ivabradine Hydrochloride (uoffisiell oversettelse): «Corlanor blokkerer den hyperpolarisasjonsaktiverte, sykliske nukleotidstyrte (HCN) kanalen som er ansvarlig for kardial pacemakerstrøm I f, som regulerer hjertefrekvensen. I kliniske elektrofysiologiske studier var de kardiale effektene mest uttalt i sinusknuten (SA-knuten), men forlengelse av AH-intervallet har forekommet, i likhet med forlengelse av PR-intervallet.» Engelsk originaltekst: "Corlanor blocks the hyperpolarization-activated cyclic nucleotide-gated (HCN) channel responsible for the cardiac pacemaker I f current, which regulates heart rate. In clinical electrophysiology studies, the cardiac effects were most pronounced in the sinoatrial (SA) node, but prolongation of the AH interval has occurred as has PR interval prolongation." ([DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d), versjon av 2026-11-09; hentet 2026-12-21). Basert på kjent farmakologi hemmer ivabradin HCN-kanaler (If-strøm) i sinusknuten og senker dermed hjertefrekvensen.

Det finnes ingen etablert sammenheng mellom HCN-hemming og hårfollikkelsyklus eller hårskaftvekst. HCN-kanaler uttrykkes i noen vev utenfor hjertet, men en rolle i hårvekst er ikke påvist. Den høye TxGNN-scoren er en nettverksbasert prediksjon og er ikke underbygd av kliniske data eller litteratur. Det er derfor ikke grunnlag for å si at mekanismen er overførbar til hypertrikose.

## Kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

## Informasjon om markedet i Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000597 | Procoralan | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/000598 | Corlentor | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/004117 | Ivabradine Zentiva | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/004187 | Ivabradine Anpharm | ivabradine | Angina Pectoris; Heart Failure | Gyldig |
| EMEA/H/C/004241 | Ivabradine Accord | ivabradine hydrochloride | Angina Pectoris; Heart Failure | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Data om advarsler, kontraindikasjoner og legemiddelinteraksjoner er ikke tilgjengelige i de sammenstilte dataene.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore uten støtte fra kliniske studier, litteratur eller en plausibel mekanisme. Evidensnivået er L5.

**For å gå videre kreves følgende:**
- En definert biologisk hypotese for hvordan HCN-hemming kan påvirke hårvekst
- Prekliniske data eller litteratursøk som direkte omhandler hypertrikose
- Data om virkningsmekanisme (MOA) fra DrugBank
- Sikkerhetsdata fra pakningsvedlegget (advarsler, kontraindikasjoner, interaksjoner)

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

