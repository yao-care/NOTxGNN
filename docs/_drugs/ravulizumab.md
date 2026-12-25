---
layout: default
title: Ravulizumab
parent: Kun modellprediksjon (L5)
nav_order: 350
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Ravulizumab: predikert ny indikasjon autosomal recessiv alvorlig medfødt nøytropeni på grunn av G6PC3-mangel (evidensnivå L5). Opprinnelig indikasjon: Paroksysmal nattlig hemoglobinuri"
monitor_inn: "RAVULIZUMAB"
predicted_indications: ["autosomal recessive severe congenital neutropenia due to G6PC3 deficiency", "cyclic hematopoiesis", "primary hyperoxaluria", "severe congenital neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "pseudo-von Willebrand disease", "X-linked severe congenital neutropenia", "primary release disorder of platelets", "megaloblastic anemia (disease)"]
---

# Ravulizumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **10** stk.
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

## Ravulizumab: Fra paroksysmal nattlig hemoglobinuri til autosomal recessiv alvorlig medfødt nøytropeni på grunn av G6PC3-mangel
{: .text-alpha }

## Oppsummering

Ravulizumab er en komplementhemmer (C5-hemmer) som opprinnelig brukes mot **paroksysmal nattlig hemoglobinuri**.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **autosomal recessiv alvorlig medfødt nøytropeni på grunn av G6PC3-mangel**, men det finnes foreløpig **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Paroksysmal nattlig hemoglobinuri |
| Predikert ny indikasjon | Autosomal recessiv alvorlig medfødt nøytropeni på grunn av G6PC3-mangel |
| TxGNN-prediksjonsscore | 0,9996 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ravulizumab (uoffisiell oversettelse): «Ravulizumab-cwvz er en terminal komplementhemmer som bindes spesifikt og med høy affinitet til komplementproteinet C5, og hemmer dermed spaltningen av det til C5a (det proinflammatoriske anafylatoksinet) og C5b (den initierende subenheten i membranangrepskomplekset [MAC eller C5b-9]), og forhindrer slik dannelse av MAC. ULTOMIRIS hemmer terminal komplementmediert intravaskulær hemolyse hos pasienter med PNH og komplementmediert trombotisk mikroangiopati (TMA) hos pasienter med aHUS.» Engelsk originaltekst: "Ravulizumab-cwvz is a terminal complement inhibitor that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a (the proinflammatory anaphylatoxin) and C5b (the initiating subunit of the membrane attack complex [MAC or C5b-9]) thus preventing MAC formation. ULTOMIRIS inhibits terminal complement-mediated intravascular hemolysis in patients with PNH and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS." ([DailyMed: Ultomiris (ravulizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9a590d9-0217-43c7-908d-e62a71279791), versjon av 2026-10-29; hentet 2026-11-19). Ravulizumab er likevel kjent som en hemmer av komplementfaktor C5, og effekten ved paroksysmal nattlig hemoglobinuri, en komplementmediert hemolytisk sykdom, er etablert.

Datagrunnlaget som er samlet for rapporten, støtter **ikke** en mekanistisk kobling til den predikerte indikasjonen. G6PC3-mangel er en metabolsk defekt i modning av myeloide celler, med økt nøytrofil apoptose og stress i endoplasmatisk retikulum. Den er ikke primært komplementdrevet. TxGNN-scoren er derfor å regne som en ren modellprediksjon.

Det samme gjelder de øvrige ni predikerte indikasjonene (rangert 2–10), som alle har evidensnivå L5 og anbefalingen «Hold»:

| Rang | Predikert indikasjon | Score | Vurdering av mekanistisk kobling |
|------|------|------|------|
| 2 | Syklisk hematopoese | 0,9994 | Skyldes hovedsakelig ELANE-mutasjoner; ingen kjent rolle for terminal komplement |
| 3 | Primær hyperoksaluri | 0,9990 | Hepatisk enzymdefekt; komplementlink kun spekulativ |
| 4 | Alvorlig medfødt nøytropeni | 0,9987 | Defekter i myeloid differensiering; ingen plausibel C5-rolle |
| 5 | Alvorlig medfødt nøytropeni (CXCR2-mangel) | 0,9986 | Kjemokinreseptordefekt uten tydelig komplementkobling |
| 6 | Primær immunsvikt (p14-mangel) | 0,9983 | Ingen C5-kobling; økt infeksjonsrisiko hos immunsvekkede |
| 7 | Pseudo-von Willebrands sykdom | 0,9982 | Trombocyttdefekt (GP1BA); ingen komplementavhengighet |
| 8 | X-bundet alvorlig medfødt nøytropeni | 0,9982 | WAS-mutasjon; ingen støttet C5-rasjonale |
| 9 | Primær frigjøringsforstyrrelse i blodplater | 0,9981 | Intrinsisk trombocyttdefekt; ingen dokumentert komplementmekanisme |
| 10 | Megaloblastær anemi | 0,9980 | Vitaminmangel; svak og spekulativ assosiasjon |

---

## Klinisk studieevidens

Det er foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er foreløpig ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004954 | Ultomiris | ravulizumab | Hemoglobinuria, Paroxysmal | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-ravulizumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ultomiris (EMA-produktnummer EMEA/H/C/004954), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Paroksysmal nattlig hemoglobinuri (PNH)
> Ultomiris er indisert til behandling av voksne og pediatriske pasienter med kroppsvekt på 10 kg eller mer med PNH:
> - hos pasienter med hemolyse med kliniske symptomer som indikerer høy sykdomsaktivitet.
> - hos pasienter som er klinisk stabile etter å ha vært behandlet med ekulizumab i minst de siste 6 månedene.

Kilde: [Ultomiris — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ultomiris-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004954; preparatomtale oppdatert 21/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ravulizumab-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf:** TxGNN-kunnskapsgrafen (PrimeKG) angir en kontraindikasjon-relasjon til **meningokokkinfeksjon**. Dette er hentet fra grafen og ikke fra preparatomtalen. Hemming av terminal komplement er generelt forbundet med økt risiko for alvorlige meningokokkinfeksjoner.
- **Legemiddelinteraksjoner:** Fire interaksjoner er funnet, alle av nivå **Minor**, med humant immunglobulin G (intravenøst, subkutant, intramuskulært, og intravenøst/subkutant kombinert).
- **Merknad ved aktuelle pasientgrupper:** Flere av de predikerte tilstandene innebærer nøytropeni eller immunsvikt. Komplementhemming kan der gi ytterligere økt infeksjonsrisiko.

Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore (evidensnivå L5), uten kliniske studier, uten litteratur og uten støttet mekanistisk kobling. Sikkerhetsdata fra preparatomtalen mangler.

<!-- review:begin no-lic-20261124b-ravulizumab-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Markedsføringstillatelsen i Norge er kansellert, og sikkerhetsdata fra preparatomtalen mangler.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ravulizumab-1 -->

**For å gå videre kreves følgende:**
- Innhenting og gjennomgang av preparatomtalen (advarsler og kontraindikasjoner), som er en blokkerende datamangel
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Prekliniske eller mekanistiske studier som viser en rolle for komplement (C5) ved den predikerte sykdommen
- Avklaring av administrasjonsvei og markedsstatus i Norge
- Vurdering av infeksjonsrisiko (særlig meningokokker) hos nøytropene og immunsvekkede pasienter

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Ultomiris (ravulizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9a590d9-0217-43c7-908d-e62a71279791) |
| 2026-11-24 | Rettet: «Markedsføringstillatelsen i Norge er kansellert, og sikkerhetsdata fra preparatomtalen mangler.» → «Sikkerhetsdata fra preparatomtalen mangler.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ultomiris lagt inn som sitat | Avsnitt med kilder lagt til | [Ultomiris — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ultomiris-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

