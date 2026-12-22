---
layout: default
title: Icatibant Acetate
parent: Kun modellprediksjon (L5)
nav_order: 242
evidence_level: L5
indication_count: 6
drugbank_id: DB06196
monitor_inn: "Icatibant"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "pseudo-von Willebrand disease", "primary release disorder of platelets", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "Glanzmann thrombasthenia"]
last_modified_at: 2026-12-22
description: "Icatibant Acetate: predikert ny indikasjon serpinopati med toksisk serpinpolymerisering (serpinopathy with toxic serpin polymerization) (evidensnivå L5)."
---

# Icatibant Acetate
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

## Icatibant Acetate: serpinopati med toksisk serpinpolymerisering (serpinopathy with toxic serpin polymerization)
{: .text-alpha }

## Oppsummering

Icatibant acetate er en selektiv bradykinin B2-reseptorantagonist. TxGNN-modellen predikerer at legemidlet kan være aktuelt for **serpinopati med toksisk serpinpolymerisering (serpinopathy with toxic serpin polymerization)**. Dette er en ren modellprediksjon: de innsamlede dataene inneholder **ingen kliniske studier** og **ingen publikasjoner** som direkte støtter denne indikasjonen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Angioedemas, Hereditary |
| Predikert ny indikasjon | serpinopati med toksisk serpinpolymerisering (serpinopathy with toxic serpin polymerization) |
| TxGNN-prediksjonsscore | 0.9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Icatibant Acetate (uoffisiell oversettelse): «Ikatibant er en kompetitiv antagonist som er selektiv for bradykinin B2-reseptoren, med en affinitet tilsvarende bradykinin. Hereditært angioødem skyldes fravær eller dysfunksjon av C1-esterasehemmer, en sentral regulator av den proteolytiske kaskaden faktor XII/kallikrein som fører til produksjon av bradykinin.» Engelsk originaltekst: "Icatibant is a competitive antagonist selective for the bradykinin B2 receptor, with an affinity similar to bradykinin. Hereditary angioedema is caused by an absence or dysfunction of C1-esterase-inhibitor, a key regulator of the Factor XII/kallikrein proteolytic cascade that leads to bradykinin production." ([DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540), versjon av 2025-07-07; hentet 2026-12-21). Ut fra generell kunnskap blokkerer icatibant bradykinin B2-reseptoren og dermed bradykininmediert vasodilatasjon og økt karpermeabilitet.

Serpinopatier med toksisk polymerisering, for eksempel alfa-1-antitrypsinmangel og nevroserpin-inklusjonslegemesykdom, skyldes at feilfoldede proteiner aggregerer. Det finnes en perifer, indirekte forbindelse via SERPING1 (C1-inhibitor). Mangel på C1-inhibitor gir bradykininoverskudd ved hereditært angioødem, men dette er en mekanisme med tap av funksjon og er forskjellig fra toksisk polymerisering. Blokkering av B2-reseptoren påvirker ikke proteinaggregeringen som driver sykdommen.

Den svært høye scoren (0,9999) gjenspeiler trolig nærhet i modellens datastruktur via serpinfamilien, ikke en farmakologisk begrunnelse. Prediksjonen bør derfor tolkes med stor forsiktighet.

## Kliniske studier

For tiden er det ingen relaterte kliniske studier registrert.

## Litteraturevidens

For tiden er det ingen relatert litteratur tilgjengelig.

## Informasjon om markedet i Norge

Legemidlet er markedsført. Etter de lokale dataene finnes det to gyldige enkeltstoffgodkjenninger (Firazyr fra Takeda Pharmaceuticals International AG og Icatibant Accord fra Accord Healthcare S.L.U.).

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000899 | Firazyr | icatibant | Angioedemas, Hereditary | Gyldig |
| EMEA/H/C/005083 | Icatibant Accord | icatibant acetate | Angioedemas, Hereditary | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellen, uten kliniske studier eller publikasjoner for denne sykdommen, og mekanismen (blokkering av B2-reseptoren) står i et svakt forhold til toksisk serpinpolymerisering. Evidensnivået er L5.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) og en grundig gjennomgang av biologien bak serpinopati og bradykininsignalering
- Prekliniske data (celle- eller dyremodeller) som viser effekt på serpinpolymerisering
- Innhenting og analyse av sikkerhetsinformasjon fra pakningsvedlegget (advarsler og kontraindikasjoner)
- Litteratursøk og søk i studieregistre spesifikt for denne sykdommen

<!-- review:begin log -->

## Kontrollogg

Nedenfor er gjennomgangsloggen for denne siden. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse); modellprediksjoner, evidensnivåer og konklusjoner er ikke omskrevet.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |
| 2026-12-21 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

