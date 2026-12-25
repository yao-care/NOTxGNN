---
layout: default
title: Sorafenib
parent: Kun modellprediksjon (L5)
nav_order: 390
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "SORAFENIB"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "female breast carcinoma", "renal pelvis carcinoma", "vulva sarcoma", "dermatofibrosarcoma protuberans"]
description: "Sorafenib: predikert ny indikasjon Liposarkom (liposarcoma) (evidensnivå L5). Opprinnelig indikasjon: Carcinoma, Hepatocellular"
---

# Sorafenib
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

## Sorafenib: Liposarkom (liposarcoma)
{: .text-alpha }

## Oppsummering i én setning

Sorafenib er en multikinasehemmer som brukes mot kreft. TxGNN-modellen forutsier at legemidlet kan ha effekt ved **liposarkom (liposarcoma)**. De innsamlede dataene inneholder **1 klinisk studie** på bløtvevssarkom generelt og **8 publikasjoner**, men ingen studie som direkte tester sorafenib ved liposarkom. Evidensnivået er derfor **L5**.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Carcinoma, Hepatocellular;Carcinoma, Renal Cell |
| Foreslått ny indikasjon | Liposarkom (liposarcoma) |
| TxGNN-prediksjonsscore | 0.9982 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Sorafenib (uoffisiell oversettelse): «Sorafenib er en kinasehemmer som reduserer tumorcelleproliferasjon in vitro. Sorafenib ble vist å hemme flere intracellulære (c-CRAF, BRAF og mutert BRAF) og celleoverflatekinaser (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3 og PDGFR-ß).» Engelsk originaltekst: "Sorafenib is a kinase inhibitor that decreases tumor cell proliferation in vitro. Sorafenib was shown to inhibit multiple intracellular (c-CRAF, BRAF and mutant BRAF) and cell surface kinases (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3, and PDGFR-ß)." ([DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0), versjon av 2023-08-28; hentet 2026-11-19). Sorafenib er likevel kjent som en multikinasehemmer som blokkerer RAF/MEK/ERK-signalveien samt VEGFR, PDGFR og KIT. Disse signalveiene (angiogenese, PDGFR-signalering og MAPK-aktivitet) antas å kunne drive vekst i bløtvevssarkomer.

Prekliniske data gir en viss biologisk plausibilitet: sorafenib hemmet vekst og MAPK-signalering i celler fra ondartet perifer nerveskjedesvulst, og modeller av dedifferensiert liposarkom viser PTEN-nedregulering og respons på hemming av PI3K-signalveien. Disse studiene gjelder imidlertid ikke sorafenib ved liposarkom i mennesker. Klinisk aktivitet av sorafenib ved sarkom ser ut til å variere med histologisk type, og den er begrenset for liposarkom spesielt.

---

## Klinisk evidens

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT00217620](https://clinicaltrials.gov/study/NCT00217620) | Fase 2 | Fullført | 51 | Sorafenib ved avansert bløtvevssarkom. Flere sarkomtyper inngikk, inkludert liposarkom, men resultatene er ikke spesifikke for liposarkom. |

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [21751200](https://pubmed.ncbi.nlm.nih.gov/21751200/) | 2012 | Fase 2-studie (enarmet, flere sarkomtyper) | Cancer | SWOG S0505: sorafenib ved avansert bløtvevssarkom |
| [24554062](https://pubmed.ncbi.nlm.nih.gov/24554062/) | 2014 | Fase 1-studie | Ann Surg Oncol | Neoadjuvant strålebehandling pluss sorafenib ved lokalavansert bløtvevssarkom i ekstremitetene |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Oversikt | Ann Oncol | Histologistyrt behandling av bløtvevssarkom |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Oversikt | Magyar onkologia | Medikamentell behandling av bløtvevssarkom etter histologisk type |
| [18413802](https://pubmed.ncbi.nlm.nih.gov/18413802/) | 2008 | Preklinisk | Mol Cancer Ther | Sorafenib hemmer vekst og MAPK-signalering i celler fra nerveskjedesvulst og dedifferensiert liposarkom |
| [23416162](https://pubmed.ncbi.nlm.nih.gov/23416162/) | 2013 | Preklinisk | Am J Pathol | Xenograftmodeller av dedifferensiert liposarkom; PTEN-nedregulering og respons på PI3K-hemming |
| [36003796](https://pubmed.ncbi.nlm.nih.gov/36003796/) | 2022 | Oversikt (PDOX-modeller) | Front Oncol | Sarkommodeller og kombinasjonsbehandling med palbociklib |

---

## Informasjon om markedet i Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000690 | Nexavar | sorafenib | Carcinoma, Hepatocellular; Carcinoma, Renal Cell | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-sorafenib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Nexavar (EMA-produktnummer EMEA/H/C/000690), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Hepatocellulært karsinom
> Nexavar er indisert til behandling av pasienter med hepatocellulært karsinom (se pkt. 5.1).

Kilde: [Nexavar — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/nexavar-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000690; preparatomtale oppdatert 28/03/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-sorafenib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Målrettet behandling (multikinasehemmer) |
| Myelosuppresjonsrisiko | Se preparatomtalen for advarsler og forsiktighetsregler |
| Emetogenisitetsklassifisering | Se preparatomtalen for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Blodstatus, lever- og nyrefunksjon, blodtrykk |
| Håndteringsbeskyttelse | Følg gjeldende retningslinjer for håndtering av kreftlegemidler |

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (100 registrerte i de innsamlede dataene; et utvalg vises):
- **Alvorlig:** dolasetron
- **Moderat:** famotidin, loperamid, deksametason, bisakodyl, klaritromycin, levofloksacin, palonosetron, naltrekson, laktulose, metronidazol (mindre)

Ytterligere sikkerhetsinformasjon, inkludert kontraindikasjoner og advarsler, finnes i preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Ingen studie har testet sorafenib spesifikt ved liposarkom. Den eneste kliniske studien omfatter bløtvevssarkom generelt, og de prekliniske dataene gjelder andre svulsttyper eller modeller. Prediksjonen bygger derfor kun på modellen og biologisk plausibilitet (evidensnivå L5).

**For å gå videre kreves følgende:**
- Data fra liposarkom-undergruppen i fase 2-studiene på bløtvevssarkom
- Dokumentasjon av virkningsmekanismen
- Sikkerhetsdata fra preparatomtalen
- Dedikert studie av sorafenib ved liposarkom før en videre vurdering

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Nexavar lagt inn som sitat | Avsnitt med kilder lagt til | [Nexavar — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/nexavar-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

