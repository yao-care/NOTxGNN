---
layout: default
title: Ceritinib
parent: Kun modellprediksjon (L5)
nav_order: 91
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Ceritinib: predikert ny indikasjon Gingival fibromatose (evidensnivå L5). Opprinnelig indikasjon: Ikke-småcellet lungekreft (Carcinoma, Non-Small-Cell Lung)"
monitor_inn: "CERITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "junctional epidermolysis bullosa"]
---

# Ceritinib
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

## Ceritinib: Fra ikke-småcellet lungekreft til gingival fibromatose
{: .text-alpha }

## Oppsummering i én setning

Ceritinib er en ALK-hemmer (tyrosinkinasehemmer) som opprinnelig brukes til behandling av ikke-småcellet lungekreft (NSCLC).
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **gingival fibromatose**,
men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne prediksjonen. Den er rent modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke-småcellet lungekreft (Carcinoma, Non-Small-Cell Lung) |
| Predikert ny indikasjon | Gingival fibromatose |
| TxGNN-prediksjonsscore | 0,9986 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ceritinib (uoffisiell oversettelse): «Ceritinib er en kinasehemmer. Mål for ceritinibs hemming identifisert i enten biokjemiske eller cellulære analyser ved klinisk relevante konsentrasjoner omfatter ALK, insulinlignende vekstfaktor 1-reseptor (IGF-1R), insulinreseptor (InsR) og ROS1.» Engelsk originaltekst: "Ceritinib is a kinase inhibitor. Targets of ceritinib inhibition identified in either biochemical or cellular assays at clinically relevant concentrations include ALK, insulin-like growth factor 1 receptor (IGF-1R), insulin receptor (InsR), and ROS1." ([DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e), versjon av 2026-10-28; hentet 2026-11-19). Ut fra kjent informasjon er ceritinib en hemmer av ALK, IGF-1R og ROS1. Effekten er vist ved ALK-positiv ikke-småcellet lungekreft, blant annet i fase 3-studien ASCEND-4 (PMID 28126333).

Det er ikke påvist noen mekanistisk sammenheng mellom disse målene og gingival fibromatose, som er en arvelig eller legemiddelindusert fibrotisk overvekst av tannkjøttet. Den høye modellscoren (0,9986) er derfor ikke støttet av kliniske eller litteraturbaserte data. Prediksjonen bør regnes som uvalidert.

Av de ti predikerte indikasjonene i dataene er det kun to (lungerelaterte svulster) som har litteratur, og denne gjelder i hovedsak ALK-positiv NSCLC, altså den opprinnelige indikasjonen, og ikke de predikerte tilstandene.

---

## Klinisk studieevidens

Foreløpig er det ingen relaterte kliniske studier registrert for gingival fibromatose.

---

## Litteraturevidens

Foreløpig er det ingen relevant litteratur tilgjengelig for gingival fibromatose.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003819 | Zykadia | ceritinib | Carcinoma, Non-Small-Cell Lung | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-ceritinib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Zykadia (EMA-produktnummer EMEA/H/C/003819), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Zykadia som monoterapi er indisert som førstelinjebehandling av voksne med anaplastisk lymfom kinase (ALK)-positiv avansert ikke-småcellet lungekreft (NSCLC).
> Zykadia som monoterapi er indisert til behandling av voksne med anaplastisk lymfom kinase (ALK)-positiv avansert ikke-småcellet lungekreft (NSCLC) tidligere behandlet med krizotinib.

Kilde: [Zykadia — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/zykadia-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003819; preparatomtale oppdatert 29/01/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ceritinib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet terapi (ALK/ROS1/IGF-1R-tyrosinkinasehemmer) |
| Risiko for myelosuppresjon | Se pakningsvedlegg for advarsler og forholdsregler |
| Emetogent potensial | Se pakningsvedlegg for advarsler og forholdsregler |
| Overvåkingspunkter | Se pakningsvedlegg for advarsler og forholdsregler |
| Håndteringsvern | Se pakningsvedlegg for advarsler og forholdsregler |

---

## Sikkerhetsvurderinger

Data om advarsler og kontraindikasjoner fra pakningsvedlegget er ikke tilgjengelige. Se pakningsvedlegget for sikkerhetsinformasjon.

- **Legemiddelinteraksjoner**: Det er registrert 100 interaksjoner i databasen. Blant de første 20 som ble gjennomgått er to klassifisert som **alvorlige (Major)**:
  - Triamcinolon
  - Budesonid

  De øvrige er klassifisert som moderate, blant annet:
  - Syrehemmere: famotidin, ranitidin, rabeprazol, omeprazol
  - Kortikosteroider: hydrokortison, deksametason, betametason
  - Antidiabetika: akarbose, alogliptin, metformin, pioglitazon, kanagliflozin, albiglutid
  - Andre: loperamid, aprepitant, bisakodyl

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er basert utelukkende på modellscore (evidensnivå L5), uten kliniske studier, litteratur eller plausibel mekanistisk kobling til gingival fibromatose.

<!-- review:begin no-lic-20261201s-ceritinib-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «I tillegg er ceritinib markedsført i Norge, med 1 gyldig godkjenning av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-ceritinib-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank, og en vurdering av om ALK/IGF-1R/ROS1-hemming har biologisk relevans for fibrotisk overvekst av tannkjøtt
- Pakningsvedlegg med advarsler og kontraindikasjoner fra regulatoriske kilder (blokkerende datamangel for sikkerhetsscreening)
- Prekliniske data (f.eks. cellemodeller for fibroblaster) som kan støtte hypotesen
- Avklaring av regulatorisk status
- Vurdering av alternative prediksjoner: de øvrige topprangerte forslagene (bl.a. lungenære svulster) har også kun evidensnivå L4–L5 og bør vurderes separat

<!-- review:begin no-lic-20261106-ceritinib-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status, siden den eneste norske/europeiske godkjenningen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-ceritinib-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden den eneste norske/europeiske godkjenningen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Zykadia lagt inn som sitat | Avsnitt med kilder lagt til | [Zykadia — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/zykadia-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

