---
layout: default
title: Glucagon
parent: Kun modellprediksjon (L5)
nav_order: 192
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "GLUCAGON"
predicted_indications: ["irritable bowel syndrome"]
description: "Glucagon: predikert ny indikasjon Irritabelt tarmsyndrom (irritable bowel syndrome) (evidensnivå L5). Opprinnelig indikasjon: Diabetes Mellitus"
---

# Glucagon
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **1** stk.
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

## Glucagon: Irritabelt tarmsyndrom (irritable bowel syndrome)
{: .text-alpha }

## Oppsummering

Glukagon er et peptidhormon som er markedsført i Norge til behandling av diabetes mellitus. TxGNN-modellen forutsier at det kan ha effekt ved **irritabelt tarmsyndrom (irritable bowel syndrome)**. Ingen studier har testet glukagon ved denne tilstanden: de to kliniske studiene og litteraturen som er koblet til prediksjonen gjelder GLP-1 og GLP-1-reseptoragonister, som er andre legemidler. Evidensnivået er derfor **L5**.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Diabetes Mellitus |
| Predikert ny indikasjon | Irritabelt tarmsyndrom (irritable bowel syndrome) |
| TxGNN-prediksjonsscore | 0.9924 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Glucagon (uoffisiell oversettelse): «Glukagon øker blodglukosekonsentrasjonen ved å aktivere glukagonreseptorer i leveren, og stimulerer dermed nedbrytning av glykogen og frigjøring av glukose fra leveren. Glykogenlagre i leveren er nødvendige for at glukagon skal gi en antihypoglykemisk effekt.» Engelsk originaltekst: "Glucagon increases blood glucose concentration by activating hepatic glucagon receptors, thereby stimulating glycogen breakdown and release of glucose from the liver. Hepatic stores of glycogen are necessary for glucagon to produce an antihypoglycemic effect." ([DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84), versjon av 2020-09-16; hentet 2026-11-19). Glukagon har likevel en etablert klinisk bruk som avslappende middel for glatt muskulatur i mage-tarmkanalen ved endoskopiske og radiologiske undersøkelser. Det gir en plausibel, men indirekte kobling til IBS-symptomer som økt tarmmotilitet og magesmerter.

Studiene som er funnet gjelder GLP-1 og analogen ROSE-010. Disse stammer fra samme proglukagon-peptidfamilie og hemmer mage-tarm-motilitet via GLP-1-reseptoren. Glukagon virker derimot via en annen reseptor (GCGR). Ekstrapolering fra GLP-1-data må derfor gjøres med stor forsiktighet, og TxGNN-scoren er en modellprediksjon som ikke erstatter klinisk evidens.

## Kliniske studier

Ingen av studiene tester glukagon. De gir kun indirekte mekanistisk støtte via GLP-1-signalering.

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT01056107](https://clinicaltrials.gov/study/NCT01056107) | Fase 1/2 | Fullført | 52 | ROSE-010 (GLP-1-analog) og mage-tarm-motorikk hos kvinner med forstoppelsesdominert IBS. Nærmeste populasjon, men ikke glukagon. |
| [NCT02731664](https://clinicaltrials.gov/study/NCT02731664) | Fase 1 | Fullført | 12 | Nativt GLP-1 mot ROSE-010 og hemming av motilitet i mage, tolvfingertarm og tomtarm hos friske. Kun mekanistisk støtte. |

## Litteratur

Ingen publikasjon undersøker glukagon ved IBS. Utvalg av de mest relevante:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [40134805](https://pubmed.ncbi.nlm.nih.gov/40134805/) | 2025 | Systematisk oversikt og metaanalyse | Frontiers in Endocrinology | GLP-1-reseptoragonister og IBS; GLP-1 og ROSE-010 hemmer tarmmotilitet. |
| [22517769](https://pubmed.ncbi.nlm.nih.gov/22517769/) | 2012 | Randomisert, placebokontrollert studie | Am J Physiol Gastrointest Liver Physiol | ROSE-010 og GI-motorikk hos kvinner med IBS-C. |
| [35234561](https://pubmed.ncbi.nlm.nih.gov/35234561/) | 2022 | Kryssanalyse av kliniske data | Scand J Gastroenterol | Smertelindring med ROSE-010 ved IBS-anfall. |
| [40697433](https://pubmed.ncbi.nlm.nih.gov/40697433/) | 2025 | Kohort | Annals of Gastroenterology | Forskrivning og seponering av GLP-1-reseptoragonister hos IBS-pasienter. |
| [30444291](https://pubmed.ncbi.nlm.nih.gov/30444291/) | 2019 | Oversikt | Experimental Physiology | Mulig rolle for GLP-1 i patofysiologien ved IBS. |
| [25427821](https://pubmed.ncbi.nlm.nih.gov/25427821/) | 2015 | Oversikt | Adv Exp Med Biol | Aerosolisert GLP-1 ved diabetes og IBS. |
| [40880735](https://pubmed.ncbi.nlm.nih.gov/40880735/) | 2025 | Observasjonsstudie | Frontiers in Nutrition | Økt sirkulerende GLP-1 etter lav-FODMAP-diett hos IBS-pasienter. |

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003848 | Baqsimi | Glucagon | Diabetes Mellitus | Gyldig |
| EMEA/H/C/005391 | Ogluo | Glucagon | Diabetes Mellitus | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-glucagon-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Begge godkjenningene er gyldige.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-glucagon-1 -->

<!-- review:begin no-lsmpc-20261225-glucagon-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Baqsimi (EMA-produktnummer EMEA/H/C/003848), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Baqsimi er indisert til behandling av alvorlig hypoglykemi hos voksne, ungdom og barn 1 år og eldre med diabetes mellitus.

Kilde: [Baqsimi — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/baqsimi-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003848; preparatomtale oppdatert 15/09/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-glucagon-1 -->

## Sikkerhetsvurderinger

Det foreligger ingen registrerte data om advarsler eller kontraindikasjoner i de innsamlede dataene. Se preparatomtalen for sikkerhetsinformasjon.

**Legemiddelinteraksjoner:** Det er registrert 25 interaksjoner, og alle viste er av nivå «Mindre» (minor). Blant dem er warfarin og en rekke betablokkere, blant annet atenolol, metoprolol, propranolol, bisoprolol, karvedilol, labetalol, nadolol og sotalol.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Ingen studier har testet glukagon ved irritabelt tarmsyndrom. Den tilgjengelige støtten gjelder GLP-1 og GLP-1-analoger, som virker via en annen reseptor, så evidensnivået er L5 og prediksjonen er foreløpig kun et forskningsspørsmål.

**For å gå videre trengs følgende:**
- Data om glukagons virkningsmekanisme (MOA)
- Preklinisk eller klinisk evidens for glukagon (GCGR-signalering) ved IBS, ikke bare for GLP-1
- Gjennomgang av preparatomtalen for advarsler og kontraindikasjoner
- Vurdering av administrasjonsvei og formulering som passer for IBS

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Baqsimi lagt inn som sitat | Avsnitt med kilder lagt til | [Baqsimi — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/baqsimi-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

