---
layout: default
title: Mannitol
parent: Kun modellprediksjon (L5)
nav_order: 257
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Mannitol: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (evidensnivå L5). Opprinnelig indikasjon: Cystisk fibrose"
monitor_inn: "MANNITOL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
---

# Mannitol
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

## Mannitol: Fra cystisk fibrose til nefrogent syndrom med uhensiktsmessig antidiurese
{: .text-alpha }

## Oppsummering i én setning

Mannitol er et osmotisk middel som opprinnelig ble godkjent (som Bronchitol, inhalasjon) for behandling av cystisk fibrose. TxGNN-modellen predikerer at det kan være effektivt ved **nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD)**, men det finnes **ingen kliniske studier** og bare **én generell oversiktsartikkel** som ikke støtter bruken. Prediksjonen er dermed ikke underbygd av klinisk evidens.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Cystisk fibrose |
| Predikert ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese |
| TxGNN-prediksjonsscore | 0,9997 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Mannitol (uoffisiell oversettelse): «Mannitol utøver, når det gis intravenøst, sin osmotiske diuretiske effekt som et oppløst stoff med relativt liten molekylstørrelse som i stor grad er begrenset til det ekstracellulære rommet. Mannitol hemmer tubulær reabsorpsjon av vann og øker utskillelsen av natrium og klorid ved å øke osmolariteten i glomerulusfiltratet.» Engelsk originaltekst: "Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate." ([DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc), versjon av 2025-08-26; hentet 2026-11-19). Basert på kjent informasjon er mannitol et osmotisk diuretikum, og effekten ved cystisk fibrose skyldes at det trekker vann inn i luftveisslimet og bedrer slimtransporten.

Mekanismen gir liten støtte for den predikerte indikasjonen. NSIAD skyldes aktiverende mutasjoner i vasopressin V2-reseptoren, så defekten ligger på reseptornivå og er ikke osmotisk. Mannitol kan i tillegg forverre hyponatremi gjennom osmotiske vannforskyvninger. Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

### Andre predikerte indikasjoner (kort oversikt)

| Rang | Predikert indikasjon | Score | Evidensnivå | Vurdering |
|---|---|---|---|---|
| 2 | Akutt pulmonal hjertesykdom | 0,9988 | L5 | Indirekte, historiske rapporter (ARDS, lungeødem); mannitol kan øke intravaskulært volum og belaste høyre hjerte |
| 3 | Anstrengelsesutløst malign hypertermi | 0,9986 | L5 | Ingen mekanistisk kobling, ingen litteratur |
| 5 | Familiær periodisk paralyse | 0,9975 | L4 | Kun rolle som bærevæske for kalium |
| 6 | Hypokalemisk periodisk paralyse | 0,9972 | L4 | Støttende rolle som fortynningsmiddel, ikke sykdomsmodifiserende |
| 7 | Medfødt multicore-myopati med ekstern oftalmoplegi | 0,9972 | L5 | Ingen evidens |
| 8 | Moderat multiminicore-sykdom med håndaffeksjon | 0,9971 | L5 | Ingen evidens |
| 9 | Nefrogen diabetes insipidus | 0,9970 | L5 | Osmotisk diurese kan forverre polyuri og dehydrering |
| 10 | Sentral kjerne-myopati (central core) | 0,9969 | L5 | Ingen evidens |

---

## Klinisk studieevidens

Det er for tiden ikke registrert noen relaterte kliniske studier for nefrogent syndrom med uhensiktsmessig antidiurese.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Oversikt | European Journal of Internal Medicine | Gjennomgang av ti vanlige fallgruver ved utredning av hyponatremi; omtaler ikke mannitol som behandling ved NSIAD |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001252 | Bronchitol | mannitol | Cystic Fibrosis | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-mannitol-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Bronchitol (EMA-produktnummer EMEA/H/C/001252), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Bronchitol er indisert for behandling av cystisk fibrose (CF) hos voksne over 18 år som en tilleggsbehandling til beste standardbehandling.

Kilde: [Bronchitol — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/bronchitol-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001252; preparatomtale oppdatert 17/02/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-mannitol-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner (fra kunnskapsgrafen, ikke preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter mannitol til blant annet leversvikt, leversykdom, hepatisk encefalopati/koma, anuri, nedsatt nyrefunksjon, lungeødem, intrakraniell blødning, trombocytopeni, nøytropeni, agranulocytose, anemi, porfyri, gallblæresykdom, søvnapné, angstlidelse, dysthymi og rusrelaterte lidelser.
- **Legemiddelinteraksjoner:** Til sammen 100 interaksjoner er registrert. Blant de viktigste er:
  - **Alvorlig (Major):** amikacin
  - **Moderat:** litium-/lamivudin-relaterte kombinasjoner (lamivudin), formoterol, salbutamol, arformoterol, amifostin, benazepril, captopril, karbamazepin, cisatrakurium, citalopram, desvenlafaxin, kanagliflozin, dapagliflozin, bisakodyl, pikosulfat, polyetylenglykol med elektrolytter, jotalaminsyre og diatrizoat
  - **Mindre (Minor):** doksysyklin

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den høye TxGNN-scoren (0,9997) er ikke støttet av kliniske studier eller relevant litteratur, og mekanismen (reseptornivådefekt ved NSIAD, risiko for forverret hyponatremi) taler snarere imot bruk. Ingen av de ti predikerte indikasjonene har evidens utover L4.

<!-- review:begin no-lic-20261201s-mannitol-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Produktet er markedsført i Norge, med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-mannitol-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner fra DMP for sikkerhetsscreening
- Prekliniske eller kliniske data som direkte undersøker mannitol ved den predikerte indikasjonen
- Avklaring av doseringsform og administrasjonsvei som kan være aktuell for den nye indikasjonen
- Vurdering av om andre predikerte indikasjoner (for eksempel akutt pulmonal hjertesykdom) er mer lovende enn rang 1

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Bronchitol lagt inn som sitat | Avsnitt med kilder lagt til | [Bronchitol — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/bronchitol-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

