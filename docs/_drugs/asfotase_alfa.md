---
layout: default
title: Asfotase Alfa
parent: Kun modellprediksjon (L5)
nav_order: 40
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Asfotase Alfa: predikert ny indikasjon Mitokondriell oksidativ fosforyleringssykdom på grunn av kjerne-DNA-avvik (evidensnivå L5). Opprinnelig indikasjon: Hypofosfatasi"
monitor_inn: "ASFOTASE ALFA"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Steel syndrome", "exocrine pancreatic insufficiency", "Scheie syndrome", "Hurler syndrome", "lysosomal storage disease with skeletal involvement", "familial apolipoprotein C-II deficiency", "esophageal varices with bleeding", "esophageal varices without bleeding", "cystinosis"]
---

# Asfotase Alfa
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

## Asfotase alfa: Fra hypofosfatasi til mitokondriell oksidativ fosforyleringssykdom på grunn av kjerne-DNA-avvik
{: .text-alpha }

## Oppsummering i én setning

Asfotase alfa er en rekombinant enzymerstatningsterapi som opprinnelig brukes til behandling av **hypofosfatasi**.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **mitokondriell oksidativ fosforyleringssykdom på grunn av kjerne-DNA-avvik**,
men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hypofosfatasi |
| Predikert ny indikasjon | Mitokondriell oksidativ fosforyleringssykdom på grunn av kjerne-DNA-avvik |
| TxGNN-prediksjonsscore | 0.9995 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (u)rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Asfotase Alfa (uoffisiell oversettelse): «HPP skyldes mangel på TNSALP-enzymaktivitet, noe som fører til forhøyede nivåer av flere TNSALP-substrater, inkludert uorganisk pyrofosfat (PPi). TNSALP er et metalloenzym som katalyserer hydrolysen av fosfomonoestere med frigjøring av uorganisk fosfat og alkohol.» Engelsk originaltekst: "HPP is caused by a deficiency in TNSALP enzyme activity, which leads to elevations in several TNSALP substrates, including inorganic pyrophosphate (PPi). TNSALP is a metallo-enzyme that catalyzes the hydrolysis of phosphomonoesters with release of inorganic phosphate and alcohol." ([DailyMed: Strensiq (asfotase alfa) prescribing information, Alexion Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3387574f-5eaa-4501-a71d-4cbfbd563031), versjon av 2025-12-12; hentet 2026-11-19). Basert på kjent informasjon er asfotase alfa et rekombinant fusjonsprotein av vevsuspesifikk alkalisk fosfatase (TNSALP). Det spalter ekstracellulære substrater som uorganisk pyrofosfat, pyridoksal-5'-fosfat og fosfoetanolamin. Virkningen er godt dokumentert ved hypofosfatasi.

Mitokondrielle OXPHOS-sykdommer skyldes derimot defekter i den intracellulære energiproduksjonen. Det er usannsynlig at en ekstracellulær enzymerstatning kan korrigere dette. Det finnes ingen etablert mekanistisk kobling mellom TNSALP-veien og mitokondriell oksidativ fosforylering.

Den høye TxGNN-scoren ser ut til å være en grafbasert prediksjon uten biologisk støtte. Den bør derfor tolkes med stor forsiktighet.

### Andre predikerte indikasjoner (alle L5, Hold)

Ingen av de ni andre toppkandidatene har kliniske studier eller litteratur. Vurderingene av mekanismen er oppsummert nedenfor.

| Rang | Sykdom | TxGNN-score | Vurdering |
|---|---|---|---|
| 2 | Steel syndrom | 0,9991 | Kun indirekte kobling via skjelettfenotyper; ingen kjent involvering av TNSALP/pyrofosfat-veien |
| 3 | Eksokrin pankreasinsuffisiens | 0,9989 | Ingen plausibel mekanisme; behandles med oral enzymerstatning |
| 4 | Scheie syndrom | 0,9985 | Mangel på alfa-L-iduronidase; asfotase alfa virker ikke på dette substratet |
| 5 | Hurler syndrom | 0,9975 | Annet enzymmål; etablert behandling er laronidase og stamcelletransplantasjon |
| 6 | Lysosomal lagringssykdom med skjelettinvolvering | 0,9973 | Bred, heterogen kategori; ingen evidens |
| 7 | Familiær apolipoprotein C-II-mangel | 0,9971 | Ingen rolle i lipidmetabolismen |
| 8 | Øsofagusvaricer med blødning | 0,9968 | Skyldes portal hypertensjon; scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens |
| 9 | Øsofagusvaricer uten blødning | 0,9968 | Samme begrunnelse som over |
| 10 | Cystinose | 0,9965 | Defekt cystintransport; svak overlapp via nyrerelatert beinsykdom |

---

## Evidens fra kliniske studier

Foreløpig er det ikke registrert noen relaterte kliniske studier.

---

## Litteraturevidens

Foreløpig er det ingen relevant litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003794 | Strensiq | asfotase alfa | Hypophosphatasia | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261106-asfotase_alfa-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Tillatelsen er registrert som avregistrert (innehaver: Alexion Europe SAS). Det finnes 1 gyldig tillatelse av 1.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Oppdatert 2026-12-01: faste antall og statuser for godkjenningene er fjernet; oppdatert status står i hurtigoversikten og i lisenstabellen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-asfotase_alfa-2 -->

---

<!-- review:begin no-lsmpc-20261225-asfotase_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Strensiq (EMA-produktnummer EMEA/H/C/003794), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Strensiq er indisert til langtids enzymerstatningsbehandling hos pasienter i alle aldre med hypofosfatasi med pediatrisk symptomdebut for å behandle skjelettmanifestasjoner av sykdommen (se
> pkt. 5.1).

Kilde: [Strensiq — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/strensiq-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003794; preparatomtale oppdatert 18/03/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-asfotase_alfa-1 -->

## Sikkerhetsvurderinger

Det foreligger ingen tilgjengelige data om advarsler eller kontraindikasjoner i de innsamlede dataene. Ingen legemiddelinteraksjoner ble funnet. Se preparatomtalen (SPC) for sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er rent modellbasert (L5) uten kliniske studier eller litteratur, og det finnes ingen plausibel biologisk kobling mellom en ekstracellulær TNSALP-erstatning og intracellulære mitokondrielle defekter.

<!-- review:begin no-lic-20261031-asfotase_alfa-1 -->

> **Kontrollrettelse (2026-10-31)**: Opprinnelig sto det: «Prediksjonen er rent modellbasert (L5) uten kliniske studier eller litteratur, og det finnes ingen plausibel biologisk kobling mellom en ekstracellulær TNSALP-erstatning og intracellulære mitokondrielle defekter. I tillegg er produktet kun registrert som avregistrert i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-10-31). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261031-asfotase_alfa-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende hull i sikkerhetsscreeningen)
- Prekliniske data eller mekanistiske studier som kan støtte en kobling til mitokondriell OXPHOS-sykdom
- Avklaring av tilgjengelighet og markedsstatus i Norge

<!-- review:begin no-lic-20261106-asfotase_alfa-3 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av tilgjengelighet og markedsstatus i Norge, siden den eneste tillatelsen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-asfotase_alfa-3 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-10-31 | Fjernet: «I tillegg er produktet kun registrert som avregistrert i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | Fjernet: «Tillatelsen er registrert som avregistrert (innehaver: Alexion Europe SAS)» | Rettet (revidert 2026-12-01; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden den eneste tillatelsen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Strensiq (asfotase alfa) prescribing information, Alexion Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3387574f-5eaa-4501-a71d-4cbfbd563031) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Strensiq lagt inn som sitat | Avsnitt med kilder lagt til | [Strensiq — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/strensiq-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

