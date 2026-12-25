---
layout: default
title: Dupilumab
parent: Kun modellprediksjon (L5)
nav_order: 135
evidence_level: L5
indication_count: 9
monitor_inn: "DUPILUMAB"
predicted_indications: ["bronchitis", "acne keloid", "exanthem (disease)", "neonatal dermatomyositis", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy"]
last_modified_at: 2026-12-25
description: "Dupilumab: predikert ny indikasjon Bronkitt (bronchitis) (evidensnivå L5). Opprinnelig indikasjon: Dermatitis, Atopic"
---

# Dupilumab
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

## Dupilumab: IL-4Rα-antistoff (monoklonalt antistoff mot type 2-betennelse) → Bronkitt (bronchitis)
{: .text-alpha }

## Oppsummering i én setning

Dupilumab er et monoklonalt antistoff som blokkerer IL-4Rα og dermed IL-4/IL-13-signalering, og som brukes ved type 2-betingede sykdommer.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **Bronkitt (bronchitis)**,
men dette støttes foreløpig bare av **1 klinisk studie** (i et tilstøtende sykdomsområde) og **11 publikasjoner**, hvorav de fleste gjelder astma og KOLS og ikke bronkitt generelt.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Dermatitis, Atopic;Prurigo;Esophageal Diseases;Asthma;Sinusitis |
| Predikert ny indikasjon | Bronkitt (bronchitis) |
| TxGNN-prediksjonsscore | 0,9992 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Dupilumab blokkerer IL-4Rα-underenheten og hemmer dermed både IL-4- og IL-13-signalering, som er kjernen i type 2-betennelse. Denne veien driver eosinofil luftveisbetennelse, slimhypersekresjon og eosinofil «plastic bronchitis». Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Dupilumab (uoffisiell oversettelse): «Dupilumab er et humant monoklonalt IgG4-antistoff som hemmer signalering via interleukin-4 (IL-4) og interleukin-13 (IL-13) ved å binde seg spesifikt til IL-4Rα-subenheten som deles av reseptorkompleksene for IL-4 og IL-13. Dupilumab hemmer IL-4-signalering via type I-reseptoren og både IL-4- og IL-13-signalering via type II-reseptoren.» Engelsk originaltekst: "Dupilumab is a human monoclonal IgG4 antibody that inhibits interleukin-4 (IL-4) and interleukin-13 (IL-13) signaling by specifically binding to the IL-4Rα subunit shared by the IL-4 and IL-13 receptor complexes. Dupilumab inhibits IL-4 signaling via the Type I receptor and both IL-4 and IL-13 signaling through the Type II receptor." ([DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780), versjon av 2026-04-22; hentet 2026-11-19).

Litteraturen som er knyttet til prediksjonen gjelder hovedsakelig astma (TRAVERSE-forlengelsesstudien og en metaanalyse av randomiserte studier) og type 2-KOLS med kronisk bronkitt-fenotype (reelle kohorter og en indirekte sammenligning med mepolizumab). Det finnes også en oversiktsartikkel om eosinofil pediatrisk «plastic bronchitis». Bare en type 2-/eosinofil undergruppe er sannsynlig å respondere; bronkitt generelt støttes ikke.

Den eneste registrerte studien (NCT04362501) gjelder kronisk rinosinusitt uten nesepolypper, ikke bronkitt. Ingen av de siterte studiene undersøker bronkitt som sykdom direkte i en kontrollert studie, og evidensnivået settes derfor til L5 selv om modellscoren er høy.

---

## Klinisk studieevidens

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04362501](https://clinicaltrials.gov/study/NCT04362501) | Fase 2 | Fullført | 33 | Randomisert, dobbeltblind, placebokontrollert studie av dupilumab ved kronisk rinosinusitt uten nesepolypper. Gir bare indirekte støtte; ingen data om bronkitt. |

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [34597534](https://pubmed.ncbi.nlm.nih.gov/34597534/) | 2022 | RCT (langtidsforlengelse) | Lancet Respir Med | TRAVERSE: langtidssikkerhet og effekt av dupilumab ved moderat til alvorlig astma |
| [30273510](https://pubmed.ncbi.nlm.nih.gov/30273510/) | 2019 | Metaanalyse av RCT-er | J Asthma | Sikkerhet og effekt av dupilumab ved ukontrollert astma |
| [39904363](https://pubmed.ncbi.nlm.nih.gov/39904363/) | 2025 | Oversikt | Tuberc Respir Dis | Farmakologisk forebygging av KOLS-forverringer |
| [42617837](https://pubmed.ncbi.nlm.nih.gov/42617837/) | 2026 | Sammenlignende kohort | Chest | Mepolizumab og dupilumab: ingen signifikant forskjell i reduksjon av forverringer ved KOLS med eosinofil fenotype |
| [42511891](https://pubmed.ncbi.nlm.nih.gov/42511891/) | 2026 | Kohort (reell bruk) | Biomedicines | Kasusserie med 12 pasienter med type 2-KOLS, kronisk bronkitt-fenotype, behandlet med dupilumab |
| [42839285](https://pubmed.ncbi.nlm.nih.gov/42839285/) | 2026 | Kohort (multisenter) | Respir Res | Reell effekt av dupilumab ved KOLS i Tyskland |
| [38488768](https://pubmed.ncbi.nlm.nih.gov/38488768/) | 2024 | Oversikt | Pediatr Pulmonol | Nye behandlinger ved eosinofil pediatrisk «plastic bronchitis» |
| [41672525](https://pubmed.ncbi.nlm.nih.gov/41672525/) | 2026 | Kasuistikk og oversikt | Intern Med | Eosinofil bronkiolitt behandlet med biologiske legemidler, blant annet dupilumab |
| [32428511](https://pubmed.ncbi.nlm.nih.gov/32428511/) | 2020 | Kohort/bildestudie | Chest | Effekt av anti-T2-biologiske legemidler på lungeventilasjon ved MR hos prednisonavhengige astmapasienter |
| [30196731](https://pubmed.ncbi.nlm.nih.gov/30196731/) | 2018 | Oversikt | Expert Opin Pharmacother | Håndtering av astma ved røykeindusert luftveissykdom |

---

## Markedsinformasjon for Norge

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261201s-dupilumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet har status som markedsført i de lokale dataene. Lisensoversikten genereres av programmet.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-dupilumab-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004390 | Dupixent | dupilumab | Dermatitis, Atopic; Prurigo; Esophageal Diseases; Asthma; Sinusitis | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-dupilumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Dupixent (EMA-produktnummer EMEA/H/C/004390), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Atopisk dermatitt
> Voksne og ungdom
> Dupixent er indisert til behandling av moderat til alvorlig atopisk dermatitt hos voksne og ungdom fra 12 år og eldre som er aktuelle for systemisk behandling.

Kilde: [Dupixent — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/dupixent-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004390; preparatomtale oppdatert 18/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-dupilumab-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner:** Det er registrert 53 mulige interaksjoner. Blant dem som er vist i datagrunnlaget:
- **Alvorlige (Major):** adalimumab, baricitinib, certolizumab pegol, kladribin
- **Moderate:** warfarin, roflumilast, alefacept, alemtuzumab, anakinra, azatioprin, canakinumab, ciklosporin, denosumab, dimetylfumarat, diroksimelfumarat, levende kolera-vaksine
- **Mindre (Minor):** ulike sinksalter (acetat, glukonat, sulfat, klorid)

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Modellscoren er høy, men ingen studier undersøker dupilumab direkte ved bronkitt. Støtten kommer fra astma, KOLS og en studie ved kronisk rinosinusitt, og bare en type 2-/eosinofil undergruppe er biologisk plausibel.

**For å gå videre trengs følgende:**
- Definere en avgrenset type 2-/eosinofil bronkitt-undergruppe (for eksempel eosinofil bronkitt eller KOLS med kronisk bronkitt-fenotype)
- Kontrollerte studier som direkte undersøker bronkitt
- Gjennomgang av preparatomtalen for advarsler og kontraindikasjoner
- Detaljerte data om virkningsmekanisme
- Vurdering av interaksjonsrisiko, særlig med andre immunmodulerende legemidler

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780) |
| 2026-12-01 | «markedsført, … gyldige» → henvisning til hurtigoversikt og tabell | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Dupixent lagt inn som sitat | Avsnitt med kilder lagt til | [Dupixent — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/dupixent-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

