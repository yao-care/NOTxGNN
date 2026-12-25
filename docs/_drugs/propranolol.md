---
layout: default
title: Propranolol
parent: Kun modellprediksjon (L5)
nav_order: 340
drugbank_id: DB00571
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Propranolol: predikert ny indikasjon Distal myopati, Tateyama-type (evidensnivå L5). Opprinnelig indikasjon: Hemangiom"
monitor_inn: "Propranolol"
predicted_indications: ["distal myopathy, Tateyama type", "congenital myopathy with excess of thin filaments", "chondroma", "cirrhotic cardiomyopathy"]
---

# Propranolol
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Propranolol: Fra hemangiom til distal myopati, Tateyama-type
{: .text-alpha }

## Oppsummering i én setning

Propranolol er en ikke-selektiv betablokker som i Norge er godkjent for behandling av hemangiom (Hemangiol). TxGNN-modellen predikerer at legemidlet kan ha effekt ved **distal myopati, Tateyama-type**, men for denne prediksjonen finnes det **ingen kliniske studier og ingen publikasjoner**. Prediksjonen er derfor kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemangiom |
| Predikert ny indikasjon | Distal myopati, Tateyama-type |
| TxGNN-prediksjonsscore | 0,9940 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (avvent) |

---

## Hvorfor er prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Propranolol (uoffisiell oversettelse): «Mekanismen for den antihypertensive effekten av propranolol er ikke fastslått. Blant faktorene som bidrar til den antihypertensive virkningen er: redusert hjerteminuttvolum, hemming av reninfrigjøring fra nyrene og reduksjon av tonisk sympatisk nerveaktivitet fra vasomotoriske sentre i hjernen.» Engelsk originaltekst: "The mechanism of the antihypertensive effect of propranolol has not been established. Among factors that contribute to the antihypertensive action are: decreased cardiac output, inhibition of renin release by the kidneys, and diminution of tonic sympathetic nerve outflow from vasomotor centers in the brain." ([DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade), versjon av 2026-08-27; hentet 2026-11-19). Ifølge farmakologidata virker propranolol på β2- og β3-adrenoseptorer. Det er en ikke-selektiv betablokker, som ved hemangiom antas å virke via antiproliferative og antiangiogene effekter.

Distal myopati av Tateyama-type er en sjelden caveolinopati (CAV3-relatert). Det er ikke etablert noen plausibel mekanisme for betablokade ved denne sykdommen, og koblingen til hemangiom er spekulativ. Den høye modellscoren bør derfor ikke tolkes som klinisk støtte.

### Andre predikerte indikasjoner

Datagrunnlaget omfatter også andre prediksjoner. Alle har lav evidens:

| Rang | Predikert indikasjon | Score | Evidensnivå | Vurdering |
|---|---|---|---|---|
| 1 | Distal myopati, Tateyama-type | 0,9940 | L5 | Hold |
| 2 | Medfødt myopati med overskudd av tynne filamenter | 0,9930 | L5 | Hold, ingen plausibel mekanisme |
| 4 | Kondrom | 0,9914 | L5 | Hold, svak kobling |
| 5 | Cirrotisk kardiomyopati | 0,9912 | L5 | Forskningsspørsmål |
| 6 | Kardiomyopati | 0,9912 | L5 | Forskningsspørsmål, gjelder hovedsakelig hypertrofisk kardiomyopati |

Rang 5 og 6 har indirekte litteratur og er i praksis de mest underbygde kandidatene.

---

## Klinisk studieevidens

For hovedprediksjonen (distal myopati, Tateyama-type) er det foreløpig ingen relaterte kliniske studier registrert. Det samme gjelder prediksjonene på rang 2 til 6.

---

## Litteraturevidens

For hovedprediksjonen finnes det foreløpig ingen relatert litteratur.

Til sammenligning er et utvalg av litteraturen for de to best underbygde alternative prediksjonene oppsummert nedenfor. Studiedesign er ikke bekreftet i flere tilfeller, og vurderingene bygger i hovedsak på titler.

**Cirrotisk kardiomyopati (rang 5)**

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38738176](https://pubmed.ncbi.nlm.nih.gov/38738176/) | 2024 | Klinisk studie (design ikke bekreftet) | Frontiers in Pharmacology | Propranolol kan korrigere forlenget QT-intervall hos pasienter med cirrhose |
| [35763518](https://pubmed.ncbi.nlm.nih.gov/35763518/) | 2022 | Klinisk studie (design ikke bekreftet) | PLoS One | Redusert kardiovaskulær effekt av betablokkere ved cirrhose, avhengig av alvorlighetsgrad |
| [32446716](https://pubmed.ncbi.nlm.nih.gov/32446716/) | 2020 | Klinisk studie (design ikke bekreftet) | Journal of Hepatology | Ikke-selektive betablokkere kan svekke sirkulasjon og nyrefunksjon ved refraktær ascites |

**Kardiomyopati (rang 6, hovedsakelig hypertrofisk kardiomyopati)**

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [6686544](https://pubmed.ncbi.nlm.nih.gov/6686544/) | 1983 | Liten fysiologisk studie | European Heart Journal | Effekt av propranolol og verapamil på diastolisk stivhet ved HCM |
| [7200796](https://pubmed.ncbi.nlm.nih.gov/7200796/) | 1982 | Hemodynamisk studie | British Heart Journal | Nifedipin kombinert med propranolol så ut til å være bedre enn nifedipin alene ved obstruktiv HCM (12 pasienter) |
| [7191199](https://pubmed.ncbi.nlm.nih.gov/7191199/) | 1980 | Klinisk studie | American Journal of Cardiology | Propranolol og arytmi ved HCM |
| [1611637](https://pubmed.ncbi.nlm.nih.gov/1611637/) | 1992 | Klinisk studie | Cardiology | Effekt av propranolol og disopyramid på venstre ventrikkelfunksjon ved HCM (19 pasienter) |
| [7192151](https://pubmed.ncbi.nlm.nih.gov/7192151/) | 1980 | Hemodynamisk studie | British Heart Journal | Propranolols effekt på myokardets oksygenforbruk og hemodynamikk ved HOCM (13 pasienter) |
| [28431779](https://pubmed.ncbi.nlm.nih.gov/28431779/) | 2017 | Legemiddelmonografi/oversikt | Profiles of Drug Substances | Propranolol brukes blant annet ved hypertrofisk kardiomyopati |

Flere andre treff for kardiomyopati er generelle legemiddelmonografier eller urelaterte arbeider (for eksempel SarcTrack og RIα-subenheten), og er ikke tatt med.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002621 | Hemangiol | propranolol hydrochloride | Hemangioma | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-propranolol-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-propranolol-1 -->

---

<!-- review:begin no-lsmpc-20261225-propranolol-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Hemangiol (EMA-produktnummer EMEA/H/C/002621), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> HEMANGIOL er indisert for behandling av voksende infantile hemangiomer som krever systemisk behandling:
> • Livstruende eller funksjonstruende hemangiom,
> • Sårdannelse på hemangiom med smerter og/eller mangel på respons på enkel sårpleie,
> • Hemangiom med fare for permanente arr eller vansiring.

Kilde: [Hemangiol — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/hemangiol-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002621; preparatomtale oppdatert 23/06/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-propranolol-1 -->

## Sikkerhetsvurderinger

Data fra preparatomtalen er ikke tilgjengelige i datagrunnlaget. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

- **Kontraindikasjoner fra kunnskapsgrafen (PrimeKG):** Disse stammer fra relasjoner mellom legemiddel og sykdom i kunnskapsgrafen, ikke fra preparatomtalen, og må verifiseres. Registrerte tilstander inkluderer blant annet bronkitt, nyresykdom, leversykdom, pankreatitt, diabetes mellitus, diabetisk ketoacidose, systemisk lupus erythematosus, myasthenia gravis, myopati og muskelsykdom, familiær periodisk paralyse, urinsyregikt, hyperparatyreoidisme, hypercalcemi, hepatisk encefalopati, anuri, angstlidelse og nevrotisk lidelse.
- **Relevans for hovedprediksjonen:** Kunnskapsgrafen lister myopati, muskelsykdom og skjelettmuskelsykdom blant tilstandene der propranolol er registrert som kontraindisert. Det taler mot prediksjonen for myopatiene og bør vurderes nøye.
- **Sikkerhetssignaler ved cirrhose:** Tre av artiklene antyder at ikke-selektive betablokkere kan gi redusert kardiovaskulær respons og svekket sirkulasjon og nyrefunksjon ved avansert cirrhose.
- **Legemiddelinteraksjoner:** Det er ikke registrert interaksjoner med andre legemidler. Datagrunnlaget inneholder kun to farmakologiske målproteinoppføringer (β2- og β3-adrenoseptor).

---

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
- Prediksjonen for distal myopati, Tateyama-type, er kun modellbasert (L5) uten kliniske studier eller litteratur. Det finnes ingen plausibel mekanisme, og kunnskapsgrafen registrerer myopati som en mulig kontraindikasjon.
- De mest lovende retningene i datagrunnlaget er kardiomyopati (særlig hypertrofisk) og cirrotisk kardiomyopati (L4, forskningsspørsmål), men evidensen er indirekte og delvis gammel.

**For å gå videre kreves følgende:**
- Hente preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Hente data om virkningsmekanisme fra DrugBank
- Utføre en systematisk litteratur- og mekanismegjennomgang for CAV3-relaterte myopatier og betaadrenerg signalering
- Vurdere prioritering av kardiomyopati og cirrotisk kardiomyopati som alternative kandidater, inkludert bekreftelse av studiedesign for de identifiserte artiklene
- Avklare markedsstatus i Norge og vurdere administrasjonsvei og formulering

<!-- review:begin no-lic-20261124b-propranolol-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklare markedsstatus i Norge, siden den eneste godkjenningen er kansellert, og vurdere administrasjonsvei og formulering» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-propranolol-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade) |
| 2026-11-24 | Rettet: «Avklare markedsstatus i Norge, siden den eneste godkjenningen er kansellert, og vurdere administrasjonsvei og formulering» → «Avklare markedsstatus i Norge og vurdere administrasjonsvei og formulering» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Hemangiol lagt inn som sitat | Avsnitt med kilder lagt til | [Hemangiol — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/hemangiol-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

