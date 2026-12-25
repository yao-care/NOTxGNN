---
layout: default
title: Natalizumab
parent: Kun modellprediksjon (L5)
nav_order: 278
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "NATALIZUMAB"
predicted_indications: ["bronchitis", "parapsoriasis", "psoriasis", "severe nonproliferative diabetic retinopathy", "acute lichenoid pityriasis"]
description: "Natalizumab: predikert ny indikasjon Bronchitis (evidensnivå L5). Opprinnelig indikasjon: Multiple Sclerosis, Relapsing-Remitting"
---

# Natalizumab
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

## Natalizumab: Bronchitis
{: .text-alpha }

## Oppsummering i én setning

Natalizumab er et monoklonalt antistoff som opprinnelig brukes til behandling av multippel sklerose (MS). TxGNN-modellen predikerer at legemidlet kan ha effekt ved **psoriasis** (den tredje høyest rangerte prediksjonen, og den med mest tilgjengelig litteratur). Det finnes **0 kliniske studier** og **17 publikasjoner**, men de er stort sett kasuistikker og oversiktsartikler med motstridende signaler, og mange handler om sikkerhet snarere enn nytte.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Multiple Sclerosis, Relapsing-Remitting;Multiple Sclerosis; Multiple Sclerosis |
| Predikert ny indikasjon | Bronchitis |
| TxGNN-prediksjonsscore | 0.9946 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold (avvent) |

<!-- review:begin no-lic-20261124b-natalizumab-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Antall tillatelser / 2 (begge trukket tilbake/kansellert)» Fjernet: raden gjentok antallet godkjenninger med status «kansellert», noe som ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); antall og status står i raden «Antall godkjenninger» og i lisenstabellen. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-natalizumab-1 -->

**Merknad:** Den høyest rangerte prediksjonen er bronkitt (score 0,9946, evidensnivå L5, ingen studier eller litteratur). Psoriasis er valgt som hovedfokus her fordi den har mest tilgjengelig litteratur. Øvrige prediksjoner (bronkitt, parapsoriasis, alvorlig ikke-proliferativ diabetisk retinopati og akutt lichenoid pityriasis) har ingen støtte fra kliniske studier og er kort omtalt under konklusjonen.

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Natalizumab (uoffisiell oversettelse): «Natalizumab bindes til α4-subenheten av α4β1- og α4β7-integriner uttrykt på overflaten av alle leukocytter unntatt nøytrofile, og hemmer den α4-medierte adhesjonen av leukocytter til deres motreseptor(er). Reseptorene for α4-familien av integriner omfatter vaskulært celleadhesjonsmolekyl-1 (VCAM-1), som uttrykkes på aktivert vaskulært endotel, og mukosalt adressin-celleadhesjonsmolekyl-1 (MAdCAM-1), som finnes på vaskulære endotelceller i mage-tarm-kanalen.» Engelsk originaltekst: "Natalizumab binds to the α4-subunit of α4β1 and α4β7 integrins expressed on the surface of all leukocytes except neutrophils, and inhibits the α4-mediated adhesion of leukocytes to their counter-receptor(s). The receptors for the α4 family of integrins include vascular cell adhesion molecule-1 (VCAM-1), which is expressed on activated vascular endothelium, and mucosal addressin cell adhesion molecule-1 (MAdCAM-1) present on vascular endothelial cells of the gastrointestinal tract." ([DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962), versjon av 2026-10-09; hentet 2026-11-19). Basert på kjent informasjon blokkerer natalizumab alfa4-integrin (VLA-4), som hemmer leukocyttenes adhesjon og migrasjon over blod-hjerne-barrieren. Effekten ved MS er godt etablert.

Psoriasis er en T-cellemediert, kronisk inflammatorisk hudsykdom. Teoretisk kan blokkering av alfa4-integrin redusere T-cellers rekruttering til huden. En liten kasusserie (PMID 33589543) beskriver bedring av samtidig psoriasis hos MS-pasienter behandlet med natalizumab.

Evidensen er imidlertid motstridende. Flere kasuistikker (PMID 35646438, 28905124, 30323758) beskriver at natalizumab har **utløst eller forverret** psoriasis, inkludert pustulær og artrittisk form. Dette paradoksale signalet svekker prediksjonen betydelig.

---

## Evidens fra kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [33589543](https://pubmed.ncbi.nlm.nih.gov/33589543/) | 2021 | Kohort/kasusserie | Neurol Neuroimmunol Neuroinflamm | Bedring av samtidig psoriasis hos 18 MS-pasienter behandlet med natalizumab |
| [40526577](https://pubmed.ncbi.nlm.nih.gov/40526577/) | 2025 | Oversikt | Dtsch Arztebl Int | Behandlingsvalg ved MS med samtidige kroniske inflammatoriske sykdommer, inkludert psoriasis |
| [35646438](https://pubmed.ncbi.nlm.nih.gov/35646438/) | 2022 | Kasuistikk | Dermatol Pract Concept | Natalizumabindusert pustulær psoriasis på håndflater og fotsåler |
| [28905124](https://pubmed.ncbi.nlm.nih.gov/28905124/) | 2018 | Kasuistikk med litteraturgjennomgang | Neurol Sci | Artrittisk psoriasis under natalizumabbehandling |
| [30323758](https://pubmed.ncbi.nlm.nih.gov/30323758/) | 2018 | Kasuistikk med litteraturgjennomgang | Case Rep Neurol | Kan natalizumab indusere eller forverre psoriasis? Plakkpsoriasis hos en 33 år gammel pasient |
| [20298966](https://pubmed.ncbi.nlm.nih.gov/20298966/) | 2010 | Oversikt | Lancet Neurol | Progressiv multifokal leukoencefalopati (PML) og JC-virus; sikkerhetskontekst |
| [24136456](https://pubmed.ncbi.nlm.nih.gov/24136456/) | 2013 | Oversikt | Curr Neurol Neurosci Rep | PML ved MS; sikkerhetskontekst |
| [25448040](https://pubmed.ncbi.nlm.nih.gov/25448040/) | 2015 | Oversikt | Pharmacol Ther | Leukocyttintegriner som terapeutiske mål ved inflammatoriske sykdommer |
| [15955735](https://pubmed.ncbi.nlm.nih.gov/15955735/) | 2005 | Oversikt | Curr Opin Pharmacol | Anti-adhesjonsterapier |
| [25083207](https://pubmed.ncbi.nlm.nih.gov/25083207/) | 2011 | Oversikt | Ther Adv Drug Saf | Immunogenisitet og andre problemer ved bruk av biologiske legemidler |

Merk: Flere av de øvrige publikasjonene i datagrunnlaget gjelder PML knyttet til monoklonale antistoffer og er sikkerhetsrelevante, men ikke evidens for effekt ved psoriasis.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000603 | Tysabri | natalizumab | Multiple Sclerosis | Gyldig |
| EMEA/H/C/005752 | Tyruko | natalizumab | Multiple Sclerosis, Relapsing-Remitting; Multiple Sclerosis | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261124b-natalizumab-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Begge tillatelsene har status «kansellert».» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-natalizumab-2 -->

---

<!-- review:begin no-lsmpc-20261225-natalizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Tyruko (EMA-produktnummer EMEA/H/C/005752), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Tyruko er indisert som sykdomsmodifiserende monoterapi hos voksne med svært aktiv relapserende remitterende multippel sklerose (RRMS) for følgende pasientgrupper:
> Pasienter med svært aktiv sykdom til tross for et fullstendig og adekvat behandlingsregime med minst én sykdomsmodifiserende behandling (for unntak og opplysninger om utvaskingsperioder, se pkt. 4.4 og 5.1).

Kilde: [Tyruko — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tyruko-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005752; preparatomtale oppdatert 25/09/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-natalizumab-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner (fra kunnskapsgraf):** Kunnskapsgrafen (PrimeKG) registrerer en kontraindikasjon med **progressiv multifokal leukoencefalopati (PML)**. Dette er ikke hentet fra preparatomtalen.
- **Legemiddelinteraksjoner:** Totalt 100 interaksjoner er identifisert. Blant de viktigste:
  - **Alvorlige (Major):** kortikosteroider (hydrokortison, triamcinolon, deksametason, betametason, budesonid, prednisolon, prednison), radioaktive/immunmodulerende midler (jobenguan I-131, ibritumomab tiuxetan, tositumomab), levamisol, trimetreksat og merkaptopurin.
  - **Moderate:** naltrekson.
  - **Milde (Minor):** sinksalter (sulfat, acetat, glukonat, klorid).
- **PML-risiko:** Litteraturen i datagrunnlaget dokumenterer gjentatte ganger risikoen for PML ved natalizumab. For en ikke-livstruende tilstand som psoriasis er dette en betydelig barriere.
- **Paradoksale hudreaksjoner:** Kasuistikker viser at natalizumab kan utløse eller forverre psoriasis.

Informasjon om advarsler og kontraindikasjoner fra preparatomtalen mangler i de sammenstilte dataene. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
Prediksjonen for psoriasis støttes bare av kasuistikker og en liten kasusserie med motstridende resultater, og ingen kliniske studier er registrert. Sikkerhetssignalet (PML og paradoksal psoriasis) er betydelig. De øvrige prediksjonene (bronkitt, parapsoriasis, diabetisk retinopati, akutt lichenoid pityriasis) har enten ingen evidens eller bare bivirkningsrapporter, og er heller ikke grunnlag for å gå videre.

<!-- review:begin no-lic-20261124b-natalizumab-3 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Sikkerhetssignalet (PML og paradoksal psoriasis) er betydelig, og begge norske tillatelser er kansellert.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-natalizumab-3 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel som må løses før sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Større observasjonsstudier eller kontrollerte studier som avklarer om natalizumab hjelper eller forverrer psoriasis
- Vurdering av nytte-risiko opp mot eksisterende godkjent psoriasisbehandling
- Avklaring av markedsstatus og tilgjengelighet i Norge

<!-- review:begin no-lic-20261124b-natalizumab-4 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av markedsstatus og tilgjengelighet i Norge, siden begge tillatelser er kansellert» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-natalizumab-4 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962) |
| 2026-11-24 | Fjernet: «&#124; Antall tillatelser &#124; 2 (begge trukket tilbake/kansellert) &#124;» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Fjernet: «Begge tillatelsene har status «kansellert».» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Sikkerhetssignalet (PML og paradoksal psoriasis) er betydelig, og begge norske tillatelser er kansellert.» → «Sikkerhetssignalet (PML og paradoksal psoriasis) er betydelig.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Avklaring av markedsstatus og tilgjengelighet i Norge, siden begge tillatelser er kansellert» → «Avklaring av markedsstatus og tilgjengelighet i Norge» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Tyruko lagt inn som sitat | Avsnitt med kilder lagt til | [Tyruko — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tyruko-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

