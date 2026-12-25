---
layout: default
title: Selpercatinib
parent: Kun modellprediksjon (L5)
nav_order: 379
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Selpercatinib: predikert ny indikasjon Pulmonal hypertensjon (evidensnivå L5). Opprinnelig indikasjon: Ikke-småcellet lungekreft"
monitor_inn: "SELPERCATINIB"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura"]
---

# Selpercatinib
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

## Selpercatinib: Fra ikke-småcellet lungekreft og skjoldbruskkjertelkreft til pulmonal hypertensjon
{: .text-alpha }

## Oppsummering

Selpercatinib er en selektiv RET-kinasehemmer som opprinnelig brukes til behandling av ikke-småcellet lungekreft og skjoldbruskkjertelkreft.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **pulmonal hypertensjon**,
men dette er rent en modellprediksjon: det finnes **0 kliniske studier** og **ingen publikasjoner** som omhandler pulmonal hypertensjon som behandlingsmål.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke-småcellet lungekreft; skjoldbruskkjertelkreft |
| Predikert ny indikasjon | Pulmonal hypertensjon |
| TxGNN-prediksjonsscore | 0,9918 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Selpercatinib (uoffisiell oversettelse): «Selperkatinib er en kinasehemmer. Selperkatinib hemmet villtype-RET og flere muterte RET-isoformer samt VEGFR1 og VEGFR3 med IC 50 -verdier fra 0,92 nM til 67,8 nM. I andre enzymanalyser hemmet selperkatinib også FGFR 1, 2 og 3 ved høyere konsentrasjoner som fortsatt var klinisk oppnåelige.» Engelsk originaltekst: "Selpercatinib is a kinase inhibitor. Selpercatinib inhibited wild-type RET and multiple mutated RET isoforms as well as VEGFR1 and VEGFR3 with IC 50 values ranging from 0.92 nM to 67.8 nM. In other enzyme assays, selpercatinib also inhibited FGFR 1, 2, and 3 at higher concentrations that were still clinically achievable." ([DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828), versjon av 2026-09-11; hentet 2026-11-19). Basert på kjent informasjon er selpercatinib en selektiv hemmer av RET-kinase, og effekten er påvist ved RET-drevet lunge- og skjoldbruskkjertelkreft.

Det er ikke påvist noen etablert mekanistisk kobling mellom RET-hemming og pulmonal hypertensjon. Enkelte kinasehemmere (f.eks. dasatinib) er assosiert med pulmonal arteriell hypertensjon, men dette er et klassespesifikt sikkerhetssignal og ikke et bevis på terapeutisk nytte.

De tre publikasjonene som ble funnet, omhandler bivirkninger av selpercatinib, RET-fusjonspositiv lungekreft og medullært skjoldbruskkjertelkarsinom ved MEN 2B. Ingen av dem tar for seg pulmonal hypertensjon. Den høye scoren (0,9918) kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Øvrige predikerte indikasjoner er migrene (score 0,9917) og migrene med hjernestammeaura (score 0,9905). Begge er også kun beregningsbaserte, uten kliniske studier eller litteratur. En spekulativ kobling kan gå via RET-signalering (GDNF/GFRα) i trigeminale sensoriske nevroner og CGRP-relaterte signalveier, men dette er ikke støttet av data.

---

## Klinisk studiedokumentasjon

Det er for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturdokumentasjon

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [39372206](https://pubmed.ncbi.nlm.nih.gov/39372206/) | 2024 | Kohort (virkelighetsbasert farmakovigilans) | Frontiers in Pharmacology | Sammenligning av bivirkningsprofiler for pralsetinib og selpercatinib i FDA-databasen over bivirkninger |
| [34178121](https://pubmed.ncbi.nlm.nih.gov/34178121/) | 2021 | Kohort (retrospektiv) | Therapeutic Advances in Medical Oncology | Selpercatinib ved RET-fusjonspositiv ikke-småcellet lungekreft behandlet gjennom tilgangsprogram (SIREN) |
| [41918669](https://pubmed.ncbi.nlm.nih.gov/41918669/) | 2026 | Kasuistikk | Cureus | Metastatisk medullært skjoldbruskkjertelkarsinom ved MEN 2B med RET M918T-mutasjon; utfordringer ved langtidsbehandling og målrettet terapi |

Ingen av publikasjonene omhandler pulmonal hypertensjon.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005375 | Retsevmo | selpercatinib | Carcinoma, Non-Small-Cell Lung; Thyroid Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261124b-selpercatinib-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Godkjenningen er kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-selpercatinib-1 -->

---

<!-- review:begin no-lsmpc-20261225-selpercatinib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Retsevmo (EMA-produktnummer EMEA/H/C/005375), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Retsevmo er indisert som monoterapi til behandling av voksne med:
> – avansert RET-fusjonspositiv ikke-småcellet lungekreft (NSCLC) som ikke tidligere er behandlet med en RET-hemmer. For biomarkørbasert pasientseleksjon, se pkt. 4.2.

Kilde: [Retsevmo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/retsevmo-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005375; preparatomtale oppdatert 14/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-selpercatinib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Målrettet terapi (selektiv RET-kinasehemmer) |
| Myelosuppresjonsrisiko | Se preparatomtalen for advarsler og forsiktighetsregler |
| Emetogenisitetsklassifisering | Se preparatomtalen for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Se preparatomtalen for advarsler og forsiktighetsregler |
| Håndteringsbeskyttelse | Se preparatomtalen for advarsler og forsiktighetsregler |

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det er registrert 100 interaksjoner. Blant de som er nevnt i de sammenstilte dataene, er følgende klassifisert som **alvorlige (Major)**:
  - Syrehemmende midler: famotidin, ranitidin, cimetidin, omeprazol, rabeprazol, deksansoprazol
  - Aprepitant
  - Deksametason
  - Klaritromycin
  - Magnesiumoksid
- Eksempler på **moderate** interaksjoner: hydrokortison, triamcinolon, betametason, budesonid, pioglitazon, loperamid, bisakodyl, polyetylenglykol og saksagliptin.

Informasjon om advarsler og kontraindikasjoner er ikke tilgjengelig; se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun modellbasert (evidensnivå L5), uten kliniske studier eller litteratur for pulmonal hypertensjon. Legemidlet har dessuten en betydelig interaksjonsbyrde, noe som svekker gjennomførbarheten.

<!-- review:begin no-lic-20261124b-selpercatinib-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Legemidlet har dessuten en betydelig interaksjonsbyrde og kun kansellert markedsføringstillatelse i Norge, noe som svekker gjennomførbarheten.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-selpercatinib-2 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) og en vurdering av om det finnes en plausibel kobling mellom RET-hemming og pulmonal hypertensjon
- Prekliniske data eller modellstudier som støtter effekt ved pulmonal hypertensjon
- Preparatomtale med advarsler og kontraindikasjoner for sikkerhetsvurdering, inkludert vurdering av risiko for pulmonale vaskulære effekter
- Avklaring av markedsstatus og tilgjengelighet i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828) |
| 2026-11-24 | Fjernet: «Godkjenningen er kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Legemidlet har dessuten en betydelig interaksjonsbyrde og kun kansellert markedsføringstillatelse i Norge, noe som svekker gjennomførbarheten.» → «Legemidlet har dessuten en betydelig interaksjonsbyrde, noe som svekker gjennomførbarheten.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Retsevmo lagt inn som sitat | Avsnitt med kilder lagt til | [Retsevmo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/retsevmo-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

