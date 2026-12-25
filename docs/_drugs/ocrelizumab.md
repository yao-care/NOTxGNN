---
layout: default
title: Ocrelizumab
parent: Kun modellprediksjon (L5)
nav_order: 292
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Ocrelizumab: predikert ny indikasjon HER2-positiv brystkreft (evidensnivå L5). Opprinnelig indikasjon: Multippel sklerose"
monitor_inn: "OCRELIZUMAB"
predicted_indications: ["HER2 positive breast carcinoma", "normal breast-like subtype of breast carcinoma", "progesterone-receptor positive breast cancer", "breast tumor luminal A or B", "progesterone-receptor negative breast cancer"]
---

# Ocrelizumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **5** stk.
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

## Okrelizumab: Fra multippel sklerose til HER2-positiv brystkreft
{: .text-alpha }

## Oppsummering

Okrelizumab er et anti-CD20-monoklonalt antistoff som opprinnelig brukes til behandling av multippel sklerose (MS). TxGNN-modellen forutsier at det kan ha effekt ved **HER2-positiv brystkreft**, men prediksjonen er rent beregningsbasert: det finnes **0 kliniske studier** og **0 publikasjoner** som støtter akkurat denne indikasjonen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Multippel sklerose |
| Predikert ny indikasjon | HER2-positiv brystkreft |
| TxGNN-prediksjonsscore | 0,9989 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Okrelizumab er et humanisert anti-CD20-antistoff som selektivt tømmer CD20-uttrykkende B-celler. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ocrelizumab (uoffisiell oversettelse): «Den nøyaktige mekanismen som ligger til grunn for den terapeutiske effekten av okrelizumab ved multippel sklerose er ukjent, men antas å involvere binding til CD20, et celleoverflateantigen som finnes på pre-B-lymfocytter og modne B-lymfocytter. Etter binding til celleoverflaten på B-lymfocytter fører okrelizumab til antistoffavhengig cellulær cytolyse og komplementmediert lyse.» Engelsk originaltekst: "The precise mechanism by which ocrelizumab exerts its therapeutic effects in multiple sclerosis is unknown, but is presumed to involve binding to CD20, a cell surface antigen present on pre-B and mature B lymphocytes. Following cell surface binding to B lymphocytes, ocrelizumab results in antibody-dependent cellular cytolysis and complement-mediated lysis." ([DailyMed: Ocrevus (ocrelizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9da42362-3bb5-4b83-b4bb-b59fd4e55f0d), versjon av 2026-05-14; hentet 2026-11-19). Basert på kjent informasjon er legemidlet godkjent for MS, der B-celledepletering har vist klar effekt.

Det er ikke påvist noen direkte mekanistisk sammenheng mellom CD20-rettet B-celledepletering og HER2-drevet brystkreft. Tumorinfiltrerende B-celler diskuteres i brystkreftimmunologi, men depletering av CD20-positive celler kan være nøytralt eller til og med skadelig. Dette er spekulativt. Den svært høye TxGNN-scoren (0,9989) er en ren modellprediksjon og bør ikke tolkes som klinisk evidens.

Merk at de øvrige toppredikasjonene (normal brystlignende subtype, progesteronreseptor-positiv, luminal A/B og progesteronreseptor-negativ brystkreft) alle er brystkrefttyper med tilsvarende score og tilsvarende mangel på evidens. Det tyder på at modellen peker på brystkreft generelt, ikke på en spesifikk subtype.

---

## Klinisk studieevidens

Foreløpig er det ikke registrert noen relaterte kliniske studier.

---

## Litteraturevidens

Det finnes ingen litteratur som evaluerer okrelizumab ved HER2-positiv brystkreft. For predikasjonen «luminal A/B brystsvulst» ble det hentet 18 publikasjoner via nøkkelordassosiasjon med legemidlet, men ingen av dem omhandler brystkreft. De mest relevante som bakgrunn om legemidlet:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [28002688](https://pubmed.ncbi.nlm.nih.gov/28002688/) | 2017 | RCT | N Engl J Med | Okrelizumab mot placebo ved primær progressiv MS (ORATORIO) |
| [28002679](https://pubmed.ncbi.nlm.nih.gov/28002679/) | 2017 | RCT | N Engl J Med | Okrelizumab mot interferon beta-1a ved relapserende MS (OPERA) |
| [40245351](https://pubmed.ncbi.nlm.nih.gov/40245351/) | 2025 | Fase 3 | Neurology | Subkutan mot intravenøs okrelizumab ved MS (OCARINA II) |
| [35176351](https://pubmed.ncbi.nlm.nih.gov/35176351/) | 2022 | Veiledning | J Allergy Clin Immunol | Sekundær hypogammaglobulinemi, relevant for sikkerhet ved anti-CD20-behandling |
| [35192158](https://pubmed.ncbi.nlm.nih.gov/35192158/) | 2022 | Oversikt | Drugs | Oversikt over okrelizumab ved MS |

Disse publikasjonene gir ingen evidens for brystkreft. De er kun bakgrunn om legemidlets sikkerhetsprofil og bruk ved MS.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004043 | Ocrevus | ocrelizumab | Multiple Sclerosis | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-ocrelizumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-ocrelizumab-1 -->

---

<!-- review:begin no-lsmpc-20261225-ocrelizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ocrevus (EMA-produktnummer EMEA/H/C/004043), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Ocrevus er indisert til behandling av voksne pasienter og barn i alderen 10 år og eldre med relapserende former for multippel sklerose (RMS) med aktiv sykdom definert ved kliniske eller bildediagnostiske funn (se pkt. 5.1).

Kilde: [Ocrevus — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ocrevus-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004043; preparatomtale oppdatert 26/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ocrelizumab-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det ble funnet 100 registrerte interaksjoner. De fleste av de viste er av moderat alvorlighetsgrad:
  - Kortikosteroider (hydrokortison, triamcinolon, deksametason, betametason, budesonid, prednisolon, prednison): moderat
  - Radiofarmaka og radioimmunoterapi (jobenguan I-131, ibritumomab tiuxetan, tositumomab, samarium-153-leksidronam): moderat
  - Albendazol, pentamidin, levamisol: moderat
  - Sinksalter (sulfat, acetat, glukonat, klorid): mindre alvorlig
- **Bakgrunn om sikkerhet**: Litteraturen peker på risiko for sekundær hypogammaglobulinemi ved anti-CD20-behandling.

Se preparatomtalen for øvrig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på en modellscore uten støtte fra kliniske studier eller litteratur (evidensnivå L5), og det finnes ingen påvist mekanistisk sammenheng mellom CD20-depletering og brystkreft.

<!-- review:begin no-lic-20261201s-ocrelizumab-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «og brystkreft. Legemidlet er markedsført i Norge, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-ocrelizumab-2 -->

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme (MOA)
- Prekliniske studier som undersøker B-celler og CD20 i brystkrefts tumormikromiljø
- Preparatomtale med advarsler og kontraindikasjoner for sikkerhetsscreening
- Avklaring av regulatorisk status i Norge og tilgjengelig administrasjonsvei

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Ocrevus (ocrelizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9da42362-3bb5-4b83-b4bb-b59fd4e55f0d) |
| 2026-12-01 | «markedsført, 1 av 1 gyldig» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført, 1 av 1 gyldig» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ocrevus lagt inn som sitat | Avsnitt med kilder lagt til | [Ocrevus — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ocrevus-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

