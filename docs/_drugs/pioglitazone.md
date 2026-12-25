---
layout: default
title: Pioglitazone
parent: Kun modellprediksjon (L5)
nav_order: 327
drugbank_id: DB01132
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Pioglitazone: predikert ny indikasjon Opsismodysplasi (evidensnivå L5). Opprinnelig indikasjon: Diabetes mellitus type 2"
monitor_inn: "PIOGLITAZONE"
predicted_indications: ["opsismodysplasia", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Pioglitazone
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

## Pioglitazon: Fra diabetes mellitus type 2 til opsismodysplasi
{: .text-alpha }

## Oppsummering i én setning

Pioglitazon er en insulinsensitiserende PPAR-gamma-agonist som opprinnelig brukes til behandling av diabetes mellitus type 2.
TxGNN-modellen predikerer at legemidlet kan være effektivt mot **opsismodysplasi** (en sjelden skjelettdysplasi),
men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne spesifikke prediksjonen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Diabetes mellitus type 2 |
| Predikert ny indikasjon | Opsismodysplasi |
| TxGNN-prediksjonsscore | 0,9959 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 6 av 6) |
| Antall godkjenninger | 6 (gyldige: 6) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pioglitazone (uoffisiell oversettelse): «ACTOS er et tiazolidindion som er avhengig av tilstedeværelse av insulin for sin virkningsmekanisme. ACTOS reduserer insulinresistens perifert og i leveren, noe som resulterer i økt insulinavhengig glukoseopptak og redusert hepatisk glukoseproduksjon. […] Pioglitazon er ikke et insulinsekretagogum.» Engelsk originaltekst: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), versjon av 2025-03-28; hentet 2026-11-19). Pioglitazon er kjent som en PPAR-gamma-agonist og insulinsensitiserer, og effekten ved diabetes mellitus type 2 er godt dokumentert.

Opsismodysplasi er en sjelden skjelettdysplasi forårsaket av mutasjoner i INPPL1 (SHIP2), som påvirker PI3K-/insulinsignalering og utvikling av vekstplaten. En spekulativ kobling via insulin-/PI3K-signalering er tenkelig, men den støttes ikke av noen studie eller litteratur. Den høye scoren (0,9959) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Andre høyt rangerte prediksjoner (alle på evidensnivå L5 og med anbefalingen «Hold») er stiv-person-spekteret (fokalt stivt lem-syndrom og klassisk stiv person-syndrom), tiaminresponsivt dysfunksjonssyndrom, flere lokaliserte lipodystrofier og pankreasagenesi. Av disse er lipodystrofiene biologisk mest plausible på grunn av PPAR-gammas rolle i adipogenese, men også her mangler data.

---

## Evidens fra kliniske studier

Foreløpig finnes ingen registrerte kliniske studier knyttet til denne indikasjonen.

---

## Litteraturevidens

Foreløpig finnes ingen relevant litteratur for opsismodysplasi.

*Merknad:* For den niende prediksjonen (pankreasagenesi) ble det hentet sju publikasjoner. De er generelle oversikter om diabetes type 2 og tiazolidindioner og omhandler ikke pankreasagenesi. De er trolig funnet gjennom treff på legemiddelnavn og regnes som indirekte og lite relevante.

---

## Markedsinformasjon for Norge

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261201s-pioglitazone-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Alle seks godkjenningene er gyldige (6 av 6 gyldige godkjenninger), og legemidlet er markedsført.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-pioglitazone-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000285 | Actos | pioglitazone hydrochloride | Diabetes Mellitus, Type 2 | Gyldig |
| EMEA/H/C/000655 | Competact | pioglitazone; metformin hydrochloride | Diabetes Mellitus, Type 2 | Gyldig |
| EMEA/H/C/000680 | Tandemact | pioglitazone; glimepiride | Diabetes Mellitus, Type 2 | Gyldig |
| EMEA/H/C/002178 | Incresync | alogliptin; pioglitazone | Diabetes Mellitus, Type 2 | Gyldig |
| EMEA/H/C/002277 | Pioglitazone Accord | pioglitazone hydrochloride | Diabetes Mellitus, Type 2 | Gyldig |
| EMEA/H/C/002324 | Pioglitazone Actavis | pioglitazone hydrochloride | Diabetes Mellitus, Type 2 | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-pioglitazone-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Actos (EMA-produktnummer EMEA/H/C/000285), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Pioglitazon er indisert som annen- eller tredjelinjebehandling av type 2 diabetes mellitus som beskrevet nedenfor:
> som monoterapi
> - til voksne pasienter (spesielt overvektige pasienter) som er utilstrekkelig kontrollert ved hjelp av diett og mosjon og som ikke kan benytte metformin pga. kontraindikasjon eller intoleranse.

Kilde: [Actos — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/actos-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000285; preparatomtale oppdatert 28/08/2023; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pioglitazone-1 -->

## Sikkerhetsvurderinger

Pakningsvedlegg med advarsler og kontraindikasjoner er ikke tilgjengelig i datagrunnlaget. Les preparatomtalen for fullstendig sikkerhetsinformasjon.

- **Kontraindikasjoner fra kunnskapsgraf (ikke fra preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter pioglitazon til blant annet kongestiv hjertesvikt, nyresykdom, leversykdom, gallblæresykdom, hypofysesvikt (hypopituitarisme og relaterte tilstander, inkl. Sheehan syndrom og Kallmann syndrom), binyrebarksvikt/Addisons sykdom, sykdom i thymus og infeksjonssykdom. Dette er grafbaserte assosiasjoner og må verifiseres mot offisiell preparatomtale.
- **Legemiddelinteraksjoner:** Totalt 100 interaksjoner er registrert. Eksempler på moderate interaksjoner: abirateron, fenylefrin, acetazolamid, formoterol, pseudoefedrin, epinefrin, hydrokortison, salbutamol, etanol, hydroklortiazid, aloe vera-blad og alpelisib. Eksempler på mindre alvorlige: nifedipin, etinylestradiol og liponsyre.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun modellbasert (L5) uten kliniske studier eller relevant litteratur. Pioglitazon er dessuten markedsført i Norge med 6 gyldige godkjenninger av 6, og sikkerhetsdata fra preparatomtalen mangler.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Prekliniske eller mekanistiske studier som knytter PPAR-gamma-/insulin-/PI3K-signalering til INPPL1-relatert skjelettdysplasi
- Systematisk litteratursøk for opsismodysplasi og vurdering av de mer plausible alternativene (lokaliserte lipodystrofier)

<!-- review:begin no-lic-20261106-pioglitazone-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Systematisk litteratursøk for opsismodysplasi og vurdering av de mer plausible alternativene (lokaliserte lipodystrofier) / Avklaring av regulatorisk status i Norge siden alle godkjenninger er opphevet» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pioglitazone-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Avklaring av regulatorisk status i Norge siden alle godkjenninger er opphevet» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-01 | «alle/begge gyldige, markedsført» → henvisning til hurtigoversikt og tabell | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Actos lagt inn som sitat | Avsnitt med kilder lagt til | [Actos — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/actos-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

