---
layout: default
title: Pentosan Polysulfate Sodium
parent: Kun modellprediksjon (L5)
nav_order: 383
evidence_level: L5
indication_count: 3
drugbank_id: DB00686
monitor_inn: "Pentosan polysulfate"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease"]
last_modified_at: 2026-12-22
description: "Pentosan Polysulfate Sodium: predikert ny indikasjon Primær frigjøringsforstyrrelse i blodplater (primary release disorder of platelets) (evidensnivå L5)."
---

# Pentosan Polysulfate Sodium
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

## Pentosan Polysulfate Sodium: Primær frigjøringsforstyrrelse i blodplater (primary release disorder of platelets)
{: .text-alpha }

## Oppsummering

Pentosanpolysulfatnatrium er et halvsyntetisk, sulfatert polysakkarid med heparinlignende antikoagulerende egenskaper. Modellen TxGNN predikerer at legemidlet kan ha effekt ved **primær frigjøringsforstyrrelse i blodplater (primary release disorder of platelets)**, men **ingen kliniske studier og ingen publikasjoner** i de samlede dataene støtter denne retningen. Prediksjonen bygger kun på modellscore, og den biologiske plausibiliteten er lav.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Cystitis, Interstitial |
| Predikert ny indikasjon | Primær frigjøringsforstyrrelse i blodplater (primary release disorder of platelets) |
| TxGNN-prediksjonsscore | 0.9971 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Clinical Pharmacology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pentosan Polysulfate Sodium (uoffisiell oversettelse): «Virkningsmekanismen til pentosanpolysulfatnatrium ved interstitiell cystitt er ikke kjent.» Engelsk originaltekst: "The mechanism of action of pentosan polysulfate sodium in interstitial cystitis is not known." ([DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593), versjon av 2024-09-18; hentet 2026-12-21). Ut fra kjent farmakologi er pentosanpolysulfat et sulfatert polysakkarid med heparinlignende antikoagulerende og svak fibrinolytisk aktivitet.

En frigjøringsforstyrrelse i blodplater innebærer svekket blodplatefunksjon. Et legemiddel med antikoagulerende virkning forventes å forverre snarere enn å korrigere en slik tilstand, og økt blødningstendens er en reell bekymring. Den høye scoren skyldes trolig en nettverksassosiasjon mellom legemidlet og trombocytt- eller koagulasjonsveier, ikke en reell behandlingsrelasjon.

Det finnes ingen mekanistisk hypotese eller prekliniske data som støtter at legemidlet kan korrigere defekten.

---

## Andre prediksjoner i dataene

Dataene inneholder to ytterligere prediksjoner, begge med evidensnivå L5, uten kliniske studier eller litteratur og med anbefaling Hold:

| Prediksjon | TxGNN-score | Vurdering |
|------|------|------|
| Glanzmanns trombasteni (Glanzmann thrombasthenia) | 0,9965 | Skyldes mangel på eller dysfunksjon av integrin αIIbβ3 (GPIIb/IIIa). Heparinlignende effekt kan forverre blødningstendensen. |
| Pseudo-von Willebrands sykdom (pseudo-von Willebrand disease) | 0,9962 | Skyldes en «gain-of-function»-defekt i GPIbα. Legemidlet kan ikke korrigere defekten, og blødningsrisikoen kan øke. |

---

## Klinisk studiedokumentasjon

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturdokumentasjon

Foreløpig er det ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004246 | Elmiron | pentosan polysulfate sodium | Cystitis, Interstitial | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Basert på legemidlets heparinlignende antikoagulerende virkning bør økt blødningsrisiko vurderes nøye ved enhver tenkt bruk ved blodplatesykdommer. Det er ikke funnet registrerte legemiddelinteraksjoner i dataene som er samlet inn for denne rapporten.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore uten kliniske studier eller litteratur, og evidensnivået er L5. Legemidlets antikoagulerende virkning taler mot nytte og kan gi økt blødningsrisiko ved blodplatesykdommer.

**For å gå videre kreves følgende:**
- En plausibel mekanistisk hypotese og prekliniske data som viser at legemidlet kan påvirke blodplatefrigjøring på en gunstig måte
- Data om virkningsmekanisme (MOA)
- Advarsler og kontraindikasjoner fra preparatomtalen (pakningsvedlegget)
- En grundig sikkerhetsvurdering med fokus på blødningsrisiko før noen videre vurdering

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

