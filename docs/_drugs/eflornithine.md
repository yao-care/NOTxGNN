---
layout: default
title: Eflornithine
parent: Kun modellprediksjon (L5)
nav_order: 140
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Eflornithine: predikert ny indikasjon Esotropi (evidensnivå L5). Opprinnelig indikasjon: Hirsutisme"
monitor_inn: "EFLORNITHINE"
predicted_indications: ["esotropia", "neurotrophic keratopathy"]
---

# Eflornithine
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **2** stk.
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

## Eflornitin: Fra hirsutisme til esotropi
{: .text-alpha }

## Oppsummering i én setning

Eflornitin er en hemmer av enzymet ornitindekarboksylase, opprinnelig godkjent for behandling av **hirsutisme** (uønsket hårvekst i ansiktet).
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **esotropi**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne prediksjonen i de data som er sammenstilt for rapporten.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hirsutisme |
| Predikert ny indikasjon | Esotropi |
| TxGNN-prediksjonsscore | 0,9985 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Eflornithine (uoffisiell oversettelse): «Eflornitin er en irreversibel hemmer av enzymet ornitindekarboksylase (ODC), det første og hastighetsbegrensende enzymet i biosyntesen av polyaminer og et transkripsjonelt mål for MYCN. Polyaminer er involvert i differensiering og proliferasjon av pattedyrceller og er viktige for neoplastisk transformasjon.» Engelsk originaltekst: "Eflornithine is an irreversible inhibitor of the enzyme ornithine decarboxylase (ODC), the first and rate-limiting enzyme in the biosynthesis of polyamines and a transcriptional target of MYCN. Polyamines are involved in differentiation and proliferation of mammalian cells and are important for neoplastic transformation." ([DailyMed: Iwilfin (eflornithine hydrochloride) prescribing information, USWM, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6716d8cc-66e6-4cee-935c-ccb85ed984f5), versjon av 2026-03-26; hentet 2026-11-19). Ut fra generell farmakologi er eflornitin en irreversibel hemmer av ornitindekarboksylase (ODC, kodet av *ODC1*), det hastighetsbegrensende enzymet i polyaminsyntesen. Mekanismen forklarer effekten ved hirsutisme, der hemming av polyaminer bremser celledeling i hårfollikler. Legemidlet brukes også ved afrikansk søvnsyke og er nylig godkjent i USA som vedlikeholdsbehandling ved høyrisiko nevroblastom.

Det er vanskelig å se en plausibel mekanistisk sammenheng mellom ODC-hemming og esotropi. Esotropi er en forstyrrelse i øyets innstilling som skyldes nevromuskulære, refraktive eller binokulære faktorer. Den svært høye TxGNN-scoren (0,9985) kommer fra TxGNN-modellen (dyp læring) og er en ren modellprediksjon uten støtte i studier eller litteratur. Scoren kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Prediksjonen bør derfor tolkes med stor forsiktighet.

Som sekundær prediksjon fremhever modellen også **nevrotrofisk keratopati** (score 0,9938). Her finnes en teoretisk kobling via polyaminenes rolle i celleproliferasjon og nerveregenerering, men polyaminmangel vil sannsynligvis svekke fremfor å fremme sårheling i hornhinnen. Effektretningen er uklar og muligens ugunstig, og koblingen er spekulativ.

## Klinisk studiedokumentasjon

Foreløpig er ingen relaterte kliniske studier registrert.

## Litteraturdokumentasjon

Foreløpig er ingen relatert litteratur tilgjengelig.

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000325 | Vaniqa | eflornithine | Hirsutism | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lsmpc-20261225-eflornithine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Vaniqa (EMA-produktnummer EMEA/H/C/000325), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling av ansiktshirsutisme hos kvinner.

Kilde: [Vaniqa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/vaniqa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000325; preparatomtale oppdatert 27/11/2024; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-eflornithine-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf (ikke preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter eflornitin til eksantem og dermatitt. Dette er ikke hentet fra preparatomtalen og må verifiseres.
- **Legemiddelinteraksjoner:** Én farmakologisk registrering, med målproteinet ornitindekarboksylase (ODC1, human). Det er ikke angitt noen interaksjon med andre legemidler eller alvorlighetsgrad.

For fullstendig sikkerhetsinformasjon (advarsler og kontraindikasjoner) må preparatomtalen konsulteres.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene for esotropi og nevrotrofisk keratopati bygger kun på modellscore (evidensnivå L5), uten kliniske studier, litteratur eller en plausibel mekanistisk kobling.

<!-- review:begin no-lic-20261201s-eflornithine-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-eflornithine-1 -->

**For å gå videre kreves følgende:**
- Hente og analysere preparatomtalens advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Innhente detaljerte MOA-data fra DrugBank
- Systematisk litteratur- og studiesøk for esotropi og nevrotrofisk keratopati
- Prekliniske data eller en mekanistisk hypotese som forklarer sammenhengen mellom ODC-hemming og de predikerte tilstandene
- Vurdering av administrasjonsvei og formulering, siden eksisterende produkt er topisk (krem) og øyeindikasjoner kan kreve en annen formulering

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Iwilfin (eflornithine hydrochloride) prescribing information, USWM, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6716d8cc-66e6-4cee-935c-ccb85ed984f5) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Vaniqa lagt inn som sitat | Avsnitt med kilder lagt til | [Vaniqa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/vaniqa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

