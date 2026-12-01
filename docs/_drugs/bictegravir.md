---
layout: default
title: Bictegravir
parent: Kun modellprediksjon (L5)
nav_order: 60
evidence_level: L5
indication_count: 3
monitor_inn: "BICTEGRAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Bictegravir: predikert ny indikasjon Felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome) (evidensnivå L5). Opprinnelig indikasjon: HIV Infections"
---

# Bictegravir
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

## Bictegravir: integrasehemmer → felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Oppsummering i én setning

Bictegravir er en integrasehemmer (INSTI) som brukes mot hiv-infeksjon.
Den TxGNN-modellen forutsier at den kan ha effekt mot **felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome)**, en sykdom hos katt.
For denne forutsigelsen finnes det **ingen kliniske studier og ingen publikasjoner** i dataene som er samlet inn til denne rapporten.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | HIV Infections |
| Foreslått ny indikasjon | Felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome) |
| TxGNN-prediksjonsscore | 0,9982 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne forutsigelsen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Bictegravir (uoffisiell oversettelse): «Integrasehemmer for humant immunsviktvirus type 1». Engelsk originaltekst: "Human immunodeficiency virus type 1 integrase inhibitor" ([ChEMBL CHEMBL3989866 (bictegravir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989866), CC BY-SA 3.0; hentet 2026-11-19). Bictegravir tilhører klassen integrase-strand-transferhemmere (INSTI), og denne klassen hemmer det virale integraseenzymet som er nødvendig for at viralt DNA settes inn i vertscellens genom.

Felint immunsviktvirus (FIV) er et lentivirus med et integraseenzym som er beslektet med det hos hiv-1. Det gjør det biologisk plausibelt at en INSTI kan virke antiviralt. Dette er likevel ikke verifisert: følsomheten til FIV-integrase for bictegravir er ikke undersøkt i de foreliggende dataene.

Den høye scoren (0,9982) er en beregningsmessig prediksjon og er ikke bevis for effekt. Indikasjonen er dessuten veterinær og ligger utenfor klinisk legemiddelutvikling for mennesker.

---

## Kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig for denne forutsigelsen.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004449 | Biktarvy | bictegravir; emtricitabine; tenofovir alafenamide; fumarate | HIV Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

Merk: Biktarvy er et kombinasjonsprodukt, og denne tillatelsen beskriver ikke godkjenningen av enkeltstoffet bictegravir.

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (81 interaksjoner registrert; de første 20 er vist i dataene):

- **Alvorlige (Major):** aluminiumhydroksid, attapulgitt, kalsiumacetat, kalsiumkarbonat, kalsiumsitrat, kalsiumglubionat, kalsiumglukonat, kalsiumlaktat, kalsiumfosfat, jern, kaolin, magaldrat, magnesiumkarbonat, magnesiumklorid, magnesiumsitrat.
- **Moderate:** aprepitant, klaritromycin, deksametason, eliglustat, glyserolfenylbutyrat.

Hovedmønsteret er at preparater med flerverdige kationer (aluminium, kalsium, magnesium, jern) kan redusere opptaket av integrasehemmere, og inntakstidspunkt må derfor vurderes.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Forutsigelsen bygger bare på en modellscore, uten kliniske studier eller publikasjoner som studerer sykdommen direkte (evidensnivå L5). Indikasjonen er i tillegg veterinær, og følsomheten til FIV-integrase for bictegravir er ikke vist.

**For å gå videre trengs følgende:**
- In vitro-data på bictegravirs aktivitet mot FIV-integrase
- Veterinærfaglig vurdering av relevans, sikkerhet og doseringsform for katt
- Data om virkningsmekanisme (MOA) og informasjon fra preparatomtalen om advarsler og kontraindikasjoner

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL3989866 (bictegravir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989866) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

