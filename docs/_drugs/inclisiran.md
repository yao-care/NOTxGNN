---
layout: default
title: Inclisiran
parent: Kun modellprediksjon (L5)
nav_order: 213
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Inclisiran: predikert ny indikasjon Kaliummangelsykdom (potassium deficiency disease) (evidensnivå L5). Opprinnelig indikasjon: Hyperkolesterolemi"
monitor_inn: "INCLISIRAN"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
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

## Inklisiran: Fra hyperkolesterolemi til kaliummangelsykdom
{: .text-alpha }

## Oppsummering i en setning

Inklisiran er et siRNA-legemiddel som ble utviklet for å behandle hyperkolesterolemi og dyslipidemi.
TxGNN-modellen forutsier at det kan være effektivt mot **kaliummangelsykdom** (potassium deficiency disease),
men for denne indikasjonen finnes det **ingen kliniske studier** og **ingen publikasjoner** som støtter prediksjonen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hyperkolesterolemi; dyslipidemi |
| Predikert ny indikasjon | Kaliummangelsykdom (potassium deficiency disease) |
| TxGNN-prediksjonsscore | 0,9993 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Inclisiran (uoffisiell oversettelse): «Inklisiran er et dobbelttrådet lite interfererende ribonukleinsyremolekyl (siRNA), konjugert på sensetråden med triantennær N-acetylgalaktosamin (GalNAc) for å fremme opptak i hepatocytter. I hepatocytter benytter inklisiran RNA-interferensmekanismen og styrer katalytisk nedbrytning av mRNA for PCSK9.» Engelsk originaltekst: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), versjon av 2026-08-19; hentet 2026-11-19). Basert på kjent informasjon er inklisiran et siRNA som er rettet mot PCSK9-mRNA i leverceller og senker LDL-kolesterol. Effekten ved hyperkolesterolemi er etablert.

Det er imidlertid ikke identifisert noen plausibel mekanistisk kobling til kaliumhomeostase. Inklisiran har ingen kjent rolle i reguleringen av kalium. Den høye TxGNN-scoren er en ren modellprediksjon uten støtte i kliniske data eller litteratur, og likheten med den opprinnelige indikasjonen er ikke vurdert.

Øvrige topp-10-prediksjoner (spiserørssykdom, atypisk aortakoarktasjon, migrene og undertyper, spiserørsmisdannelse, aortamisdannelse, spiserørssår og Raynauds sykdom) har heller ingen etablert mekanistisk kobling og ingen støttende evidens. Alle er vurdert til L5 og «Hold».

---

## Evidens fra kliniske studier

For kaliummangelsykdom er det for tiden ingen relaterte kliniske studier registrert.

For informasjon: Under prediksjonen «aortamisdannelse» (rang 8) er to fase 3-studier med inklisiran koblet til legemidlet. De gjelder barn med familiær hyperkolesterolemi, ikke aortamisdannelse, og gir ingen støtte for noen av de predikerte indikasjonene.

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT06597019](https://clinicaltrials.gov/study/NCT06597019) | Fase 3 | Rekrutterer | 60 | Inklisiran vs. placebo hos barn (6 til under 12 år) med heterozygot familiær hyperkolesterolemi; sikkerhet, toleranse og effekt |
| [NCT06597006](https://clinicaltrials.gov/study/NCT06597006) | Fase 3 | Rekrutterer | 9 | Inklisiran vs. placebo hos barn (2 til under 12 år) med homozygot familiær hyperkolesterolemi; sikkerhet, toleranse og effekt |

---

## Litteraturevidens

For tiden finnes det ingen relatert litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005333 | Leqvio | inclisiran | Hypercholesterolemia; Dyslipidemias | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

Innehaver: Novartis Europharm Limited.

<!-- review:begin no-lic-20261106-inclisiran-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Tillatelsen er avregistrert (status: «cancelled»). Innehaver: Novartis Europharm Limited.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-inclisiran-1 -->

---

<!-- review:begin no-lsmpc-20261225-inclisiran-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Leqvio (EMA-produktnummer EMEA/H/C/005333), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Leqvio er indisert hos voksne med primær hyperkolesterolemi (heterozygot familiær og ikke-familiær) eller blandet dyslipidemi, som tillegg til diett, og hos pediatriske pasienter i alderen 12 år og eldre med heterozygot familiær hyperkolesterolemi (HeFH):
> • i kombinasjon med et statin eller statin sammen med andre lipidsenkende behandlinger hos pasienter som ikke oppnår LDL-C-mål med maksimal tolerert dose av et statin, eller
> • alene eller i kombinasjon med andre lipidsenkende behandlinger hos pasienter som er statinintolerante, eller der et statin er kontraindisert.

Kilde: [Leqvio — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/leqvio-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005333; preparatomtale oppdatert 18/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-inclisiran-1 -->

## Sikkerhetsvurderinger

Det er ikke funnet data om legemiddelinteraksjoner. Se preparatomtalen (pakningsvedlegget) for sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen om kaliummangelsykdom bygger kun på en modellscore (evidensnivå L5), uten kliniske studier, litteratur eller plausibel mekanistisk kobling. Inklisirans virkning på PCSK9 og LDL-kolesterol har ingen kjent sammenheng med kaliumhomeostase.

<!-- review:begin no-lic-20261106-inclisiran-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Inklisirans virkning på PCSK9 og LDL-kolesterol har ingen kjent sammenheng med kaliumhomeostase. I tillegg er den eneste registrerte tillatelsen avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-inclisiran-2 -->

**For å gå videre kreves følgende:**
- Innhenting av preparatomtale med advarsler og kontraindikasjoner (kritisk datagap som blokkerer sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme (MOA)
- Mekanistisk eller prekliniske data som kan begrunne en kobling mellom PCSK9-hemming og kaliumhomeostase
- Avklaring av markedsstatus i Norge
- Vurdering av likhet mellom opprinnelig og ny indikasjon, samt kompatibilitet for administrasjonsvei

<!-- review:begin no-lic-20261106-inclisiran-3 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus i Norge, siden tillatelsen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-inclisiran-3 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Tillatelsen er avregistrert (status: «cancelled»)» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «I tillegg er den eneste registrerte tillatelsen avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden tillatelsen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Leqvio lagt inn som sitat | Avsnitt med kilder lagt til | [Leqvio — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/leqvio-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

