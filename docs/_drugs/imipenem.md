---
layout: default
title: Imipenem
parent: Kun modellprediksjon (L5)
nav_order: 211
drugbank_id: DB01598
evidence_level: L5
indication_count: 9
monitor_inn: "Imipenem"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "sinusitis", "chronic rhinosinusitis", "typhoid fever", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "eosinophilia-myalgia syndrome"]
last_modified_at: 2026-11-24
description: "Imipenem: predikert ny indikasjon Diffus sklerodermi (diffuse scleroderma) (evidensnivå L5). Opprinnelig indikasjon: Gram-Negative Bacterial Infections"
---

# Imipenem
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **9** stk.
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

## Imipenem: karbapenem-antibiotikum (hemmer bakteriell celleveggsyntese) → diffus sklerodermi (diffuse scleroderma)
{: .text-alpha }

## Kort oppsummering

Imipenem er et bredspektret karbapenem-antibiotikum som brukes mot infeksjoner med gramnegative bakterier. TxGNN-modellen predikerer at legemidlet kan være aktuelt ved **diffus sklerodermi (diffuse scleroderma)**, men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen. Prediksjonen er derfor kun modellbasert.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Gram-Negative Bacterial Infections |
| Predikert ny indikasjon | Diffus sklerodermi (diffuse scleroderma) |
| TxGNN-prediksjonsscore | 0,9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Imipenem (uoffisiell oversettelse): «Hemmer av bakterielt penicillinbindende protein». Engelsk originaltekst: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708), CC BY-SA 3.0; hentet 2026-11-19). Imipenem tilhører karbapenemene, som hemmer bakteriell celleveggsyntese via penicillinbindende proteiner.

Diffus sklerodermi er en autoimmun, fibrotisk sykdom. Det er ingen plausibel mekanistisk kobling mellom en antibakteriell virkning og patologien ved sklerodermi. Den høye scoren er en ren grafbasert modellprediksjon uten støtte i studier eller litteratur. Prediksjonen bør derfor tolkes med stor forsiktighet.

## Klinisk studiedokumentasjon

Foreløpig er det ingen relaterte kliniske studier registrert.

## Litteraturdokumentasjon

Foreløpig er det ingen relatert litteratur tilgjengelig.

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004808 | Recarbrio | imipenem monohydrate; cilastatin sodium; relebactam monohydrate | Gram-Negative Bacterial Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

Merk: Recarbrio er et kombinasjonsprodukt, og lisensen beskriver ikke godkjenningen av enkeltstoffet imipenem.

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (15 registrerte; de viktigste):
- **Alvorlige (Major):** bupropion, iohexol, iopamidol
- **Moderate:** warfarin, dikumarol, teofyllin, aminofyllin, dyfyllin, oksytrifyllin, ciklosporin, mykofenolsyre, pemetreksed, etinylestradiol, lindan, polyetylenglykol (3350 med elektrolytter)

For øvrig sikkerhetsinformasjon, se preparatomtalen.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for diffus sklerodermi har ingen kliniske studier, ingen litteratur og ingen plausibel mekanistisk forklaring. Evidensnivået er L5, og modellscoren alene er ikke tilstrekkelig grunnlag for videre utvikling.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) og en begrunnet biologisk kobling til fibrotisk/autoimmun patologi
- Prekliniske studier (f.eks. fibrosemodeller) som direkte undersøker sykdommen
- Gjennomgang av preparatomtalens advarsler og kontraindikasjoner
- Vurdering av antimikrobiell resistens og forvaltning ved ikke-infeksiøs bruk av et reserveantibiotikum

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

