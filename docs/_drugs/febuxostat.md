---
layout: default
title: Febuxostat
parent: Moderat evidens (L3-L4)
nav_order: 171
evidence_level: L4
indication_count: 3
last_modified_at: 2026-12-25
description: "Febuxostat: predikert ny indikasjon Renal hypourikemi (hypouricemia, renal) (evidensnivå L4). Opprinnelig indikasjon: Gikt"
monitor_inn: "FEBUXOSTAT"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
---

# Febuxostat
{: .fs-9 }

Evidensnivå: **L4** | Predikerte indikasjoner: **3** stk.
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

## Febuxostat: Fra gikt til renal hypourikemi
{: .text-alpha }

## Oppsummering i én setning

Febuxostat er en xantinoksidasehemmer som opprinnelig brukes til behandling av gikt og hyperurikemi.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **renal hypourikemi**, men støtten er svært svak: kun **1 klinisk studie** (med uklar relevans) og **2 publikasjoner** (en oversiktsartikkel og en kasuistikk) peker i denne retningen. Mekanistisk er forslaget dessuten tvilsomt, siden legemidlet senker urinsyre ytterligere hos pasienter som allerede har lav urinsyre.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Gikt |
| Predikert ny indikasjon | Renal hypourikemi (hypouricemia, renal) |
| TxGNN-prediksjonsscore | 0,9999 |
| Evidensnivå | L4 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 3 av 3) |
| Antall godkjenninger | 3 (gyldige: 3) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig (eller ikke)?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Febuxostat (uoffisiell oversettelse): «ULORIC, en xantinoksidasehemmer, oppnår sin terapeutiske effekt ved å redusere urinsyre i serum. ULORIC forventes ikke å hemme andre enzymer som er involvert i purin- og pyrimidinsyntese og -metabolisme ved terapeutiske konsentrasjoner.» Engelsk originaltekst: "ULORIC, a xanthine oxidase inhibitor, achieves its therapeutic effect by decreasing serum uric acid. ULORIC is not expected to inhibit other enzymes involved in purine and pyrimidine synthesis and metabolism at therapeutic concentrations." ([DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd), versjon av 2025-12-24; hentet 2026-11-19). Febuxostat er likevel kjent som en ikke-purin, selektiv hemmer av xantinoksidoreduktase, som senker serumurinsyre. Effekten ved gikt og hyperurikemi er godt etablert.

Renal hypourikemi kjennetegnes av lav serumurinsyre på grunn av defekt reabsorpsjon av urat i nyrene (for eksempel tap av funksjon i URAT1/SLC22A12 eller GLUT9). Å senke urinsyren ytterligere er mekanistisk kontraintuitivt. Den eneste plausible koblingen er et tilfelle i litteraturen der febuxostat ble forsøkt for å forebygge treningsutløst akutt nyreskade (EIAKI) hos en ung pasient med renal hypourikemi. Mulige mekanismer er redusert urat-belastning i urinen og mindre oksidativt stress fra xantinoksidase. Dette er en hypotese, ikke påvist klinisk nytte.

Den svært høye TxGNN-scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens, snarere enn et reelt terapeutisk rasjonale.

**Andre predikerte indikasjoner (kort omtale):**
- **Partiell HPRT-mangel** (score 0,9998): Febuxostat reduserer urinsyreproduksjonen og kan være et alternativ til allopurinol, men korrigerer ikke enzymdefekten. Økt xantinbelastning gir risiko for xantinnefropati eller steiner. Støtten består kun av kasuistikker. Evidensnivå L4.
- **Lesch-Nyhans syndrom** (score 0,9968): Febuxostat kan kontrollere hyperurikemi og urat-relaterte komplikasjoner, men påvirker ikke de nevrologiske og atferdsmessige symptomene. Støtten er begrenset til små pediatriske serier og en kasuistikk. Evidensnivå L4.

---

## Evidens fra kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04398251](https://clinicaltrials.gov/study/NCT04398251) | Fase 4 | Ukjent | 100 | Prospektiv kontrollert studie av hvordan urinsyrekontroll påvirker tilbakefall av steiner og nyrefunksjon hos pasienter med hyperurikemi og nyrestein. Relevansen for renal hypourikemi er lav (vurdert som C), og studien kan ikke regnes som direkte evidens. |

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [36754409](https://pubmed.ncbi.nlm.nih.gov/36754409/) | 2023 | Kasuistikk/oversikt | Internal Medicine | 16 år gammel japansk fotballspiller med familiær renal hypourikemi (URAT1-mutasjoner) og tilbakevendende treningsutløst nyreskade; febuxostat vurdert som profylakse når hydrering ikke var nok. |
| [31650389](https://pubmed.ncbi.nlm.nih.gov/31650389/) | 2020 | Oversiktsartikkel | Clinical Rheumatology | Narrativ oppdatering om hypourikemi (serumurat < 2 mg/dL), årsaker og hva revmatologer bør vite. |

---

## Markedsinformasjon for Norge

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261201s-febuxostat-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Alle tre markedsføringstillatelsene er gyldige, og legemidlet er markedsført.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-febuxostat-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000777 | Adenuric | febuxostat | Gout | Gyldig |
| EMEA/H/C/004374 | Febuxostat Viatris (previously Febuxostat Mylan) | febuxostat | Hyperuricemia; Arthritis, Gouty; Gout | Gyldig |
| EMEA/H/C/004773 | Febuxostat Krka | febuxostat | Hyperuricemia; Gout | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-febuxostat-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Adenuric (EMA-produktnummer EMEA/H/C/000777), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling av kronisk hyperurikemi der uratavsetninger allerede har oppstått (inkludert tidligere eller nåværende tofus og/eller urinsyregikt).
> ADENURIC er indisert til voksne.

Kilde: [Adenuric — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/adenuric-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000777; preparatomtale oppdatert 26/02/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-febuxostat-1 -->

## Sikkerhetsvurderinger

- **Kunnskapsgrafbaserte kontraindikasjoner** (fra TxGNN-kunnskapsgrafen, ikke fra preparatomtale): hjerneslag/cerebrovaskulær sykdom, cerebralt infarkt, hjerteinfarkt, koronar trombose og hemoglobinopati.
- **Legemiddelinteraksjoner** (22 registrert totalt). Alvorlige (Major):
  - Merkaptopurin
  - Azatioprin
  - Leflunomid
  - Teriflunomid

  Moderate interaksjoner omfatter blant annet teofyllin, dyfyllin, aminofyllin, oksytrifyllin, metotreksat, tioguanin, klofarabin, epirubicin, trabektedin, brentuksimab vedotin, naltrekson, asparaginase, pegaspargase og interferon beta-1a/-1b/peginterferon beta-1a.

Se preparatomtalen for fullstendig informasjon om advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Mekanismen er motstridende (ytterligere senking av en allerede lav urinsyre), og evidensen består av én studie med uklar relevans samt en oversikt og en kasuistikk. Den høye TxGNN-scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Febuxostat er markedsført i Norge med 3 gyldige markedsføringstillatelser av 3.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner (kritisk datamangel som blokkerer sikkerhetsscreening)
- Verifisering av NCT04398251 (tilstand, intervensjon og relevans)
- Kontrollerte data eller større kasuistiske serier som viser nytte og sikkerhet ved renal hypourikemi
- Vurdering av kardiovaskulær risiko, gitt kontraindikasjonssignalene for hjerte- og hjernekarsykdom
- Avklaring av regulatorisk status i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Uloric (febuxostat) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=54de10ef-fe5f-4930-b91d-6bbb04c664bd) |
| 2026-12-01 | «alle/begge gyldige, markedsført» → henvisning til hurtigoversikt og tabell | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Adenuric lagt inn som sitat | Avsnitt med kilder lagt til | [Adenuric — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/adenuric-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

