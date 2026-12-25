---
layout: default
title: Tecovirimat
parent: Kun modellprediksjon (L5)
nav_order: 402
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Tecovirimat: predikert ny indikasjon Hordeolum (evidensnivå L5). Opprinnelig indikasjon: Poxviridae-infeksjoner, kukopper, apekopper, vaccinia, kopper"
monitor_inn: "TECOVIRIMAT"
predicted_indications: ["hordeolum", "vibrio infectious disease", "Klebsiella infectious disease", "noma", "coinfection", "infective dermatitis associated with HTLV-1", "Arterivirus infectious disease", "arbovirus infection", "escherichia coli infection"]
---

# Tecovirimat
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

## Tecovirimat: Fra kopper og apekopper til hordeolum
{: .text-alpha }

## Sammendrag i én setning

Tecovirimat er et antiviralt middel som opprinnelig brukes mot infeksjoner med ortopoxvirus (kopper, apekopper, kukopper og vaccinia).
TxGNN-modellen rangerer **hordeolum (byller på øyelokket)** øverst, men dette er sannsynligvis en modellartefakt uten støtte i data. Den eneste biologisk plausible prediksjonen er **vaccinia**, som i praksis allerede ligger innenfor den opprinnelige indikasjonen, med **0 kliniske studier** og **19 publikasjoner** (hovedsakelig oversiktsartikler om apekopper) i de samlede dataene.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Poxviridae-infeksjoner, kukopper, apekopper, vaccinia, kopper |
| Predikert ny indikasjon (rangert først) | Hordeolum |
| TxGNN-prediksjonsscore | 0,9966 |
| Evidensnivå | L5 (kun modellprediksjon) |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Tecovirimat (uoffisiell oversettelse): «Hemmer av kappefosfolipase OPG057». Engelsk originaltekst: "Envelope phospholipase OPG057 inhibitor" ([ChEMBL CHEMBL1257073 (tecovirimat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257073), CC BY-SA 3.0; hentet 2026-11-19). Ut fra kjent informasjon hemmer tecovirimat orthopoxvirusets envelope-protein p37 (VP37), som er nødvendig for dannelse av omhyllede viruspartikler og spredning av viruset mellom celler.

**Hordeolum (rang 1):** Hordeolum er vanligvis en lokal bakteriell infeksjon (oftest *Staphylococcus aureus*) i en kjertel i øyelokket. Tecovirimat har ingen kjent antibakteriell virkning, og den høye scoren er mest sannsynlig en artefakt fra grafprediksjonen. Det samme gjelder de andre toppredikerte bakterielle tilstandene (vibrio-infeksjon, Klebsiella-infeksjon, noma, *E. coli*-infeksjon), samt HTLV-1-assosiert infektiøs dermatitt, arterivirus- og arbovirusinfeksjoner. Alle disse mangler mekanistisk grunnlag, kliniske studier og relevant litteratur.

**Koinfeksjon (rang 6):** Begrepet er uspesifikt. Litteraturen omhandler mpox sammen med hiv, VZV, syfilis og andre infeksjoner, der tecovirimat kun virker på ortopoxvirus-komponenten.

---

## Klinisk studieevidens

Foreløpig ingen relaterte kliniske studier registrert for noen av de predikerte indikasjonene i de samlede dataene. Kliniske studier på mpox (utenfor dette datasettet) bør verifiseres separat. Én av oversiktsartiklene (PMID 40210872) uttaler at effekten av tecovirimat i nyere kliniske studier er langt fra tilfredsstillende.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [39401235](https://pubmed.ncbi.nlm.nih.gov/39401235/) | 2024 | Oversikt | JAMA | Klinisk presentasjon, diagnostikk og behandlingsstrategier ved mpox |
| [36403582](https://pubmed.ncbi.nlm.nih.gov/36403582/) | 2023 | Oversikt | Lancet | Oversikt over apekopper, et ortopoxvirus i samme slekt som variola, vaccinia og kukopper |
| [38069596](https://pubmed.ncbi.nlm.nih.gov/38069596/) | 2024 | Systematisk oversikt | J Chemother | Systematisk gjennomgang av vaksinasjon og behandling av mpox (69 artikler) |
| [37131608](https://pubmed.ncbi.nlm.nih.gov/37131608/) | 2023 | Oversikt | bioRxiv | Antivirale midler mot apekopper; tecovirimat og brincidofovir |
| [36961984](https://pubmed.ncbi.nlm.nih.gov/36961984/) | 2023 | Oversikt | J Med Chem | Oversikt over antivirale midler mot MPXV og andre ortopoxvirus |
| [35763248](https://pubmed.ncbi.nlm.nih.gov/35763248/) | 2022 | Oversikt | Drugs | Forebygging og behandling av apekopper, inkludert vaksiner og lagrede mottiltak |
| [38801586](https://pubmed.ncbi.nlm.nih.gov/38801586/) | 2024 | Oversikt | Adv Exp Med Biol | Behandling og vaksinasjon mot kopper og apekopper |
| [36374026](https://pubmed.ncbi.nlm.nih.gov/36374026/) | 2022 | Oversikt | Antimicrob Agents Chemother | Tecovirimat mot human apekopper; effektdata hovedsakelig fra dyremodeller, ingen alvorlige bivirkninger i sikkerhetsstudier |
| [32882158](https://pubmed.ncbi.nlm.nih.gov/32882158/) | 2021 | Oversikt | Expert Rev Anti Infect Ther | Tecovirimat ved kopper og utvidet anti-ortopoxvirus-bruk; godkjent av FDA i 2018 |
| [41790953](https://pubmed.ncbi.nlm.nih.gov/41790953/) | 2026 | Prekliniske | Emerg Microbes Infect | Laktoferrin blokkerer ortopoxvirus-inntrengning; additiv effekt sammen med tecovirimat eller brincidofovir |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005248 | Tecovirimat SIGA | tecovirimat | Poxviridae Infections; Cowpox; Monkeypox; Vaccinia; Smallpox | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-tecovirimat-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Denne godkjenningen er gyldig. Det finnes 1 gyldig godkjenning av 1 i Norge.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-tecovirimat-2 -->

---

<!-- review:begin no-lsmpc-20261225-tecovirimat-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Tecovirimat SIGA (EMA-produktnummer EMEA/H/C/005248), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Tecovirimat SIGA er indisert til voksne og barn med en kroppsvekt på minst 13 kg for behandling av følgende virale infeksjoner:
> o kopper o kukopper

Kilde: [Tecovirimat SIGA — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tecovirimat-siga-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005248; preparatomtale oppdatert 17/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-tecovirimat-1 -->

## Sikkerhetsbetraktninger

Se preparatomtalen for sikkerhetsinformasjon. Data om advarsler og kontraindikasjoner fra preparatomtalen mangler i de samlede dataene, og ingen legemiddelinteraksjoner ble funnet. Én oversiktsartikkel (PMID 36374026) rapporterer at sikkerhetsstudier på mennesker ikke viste alvorlige bivirkninger.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den toppredikerte indikasjonen (hordeolum) og de øvrige bakterielle og ikke-ortopoxvirale prediksjonene mangler både mekanistisk grunnlag og klinisk evidens, og er mest sannsynlig modellartefakter.

<!-- review:begin no-lic-20261201s-tecovirimat-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Preparatet er markedsført i Norge, med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-tecovirimat-1 -->

**For å gå videre kreves følgende:**
- Hente og analysere sikkerhetsinformasjon (advarsler, kontraindikasjoner) fra preparatomtalen, som er en blokkerende datamangel
- Supplere data om virkningsmekanisme (MOA) fra DrugBank
- Verifisere kliniske studier på mpox og andre ortopoxvirus utenfor dette datasettet, inkludert nyere studier med tvilsomme effektresultater
- Avklare regulatorisk status i Norge

<!-- review:begin no-lic-20261106-tecovirimat-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklare regulatorisk status i Norge, siden den eneste godkjenningen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-tecovirimat-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden den eneste godkjenningen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL1257073 (tecovirimat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257073) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «gyldig, 1 av 1» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Tecovirimat SIGA lagt inn som sitat | Avsnitt med kilder lagt til | [Tecovirimat SIGA — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tecovirimat-siga-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

