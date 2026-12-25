---
layout: default
title: Insulin Human
parent: Kun modellprediksjon (L5)
nav_order: 220
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Insulin Human: predikert ny indikasjon Autoimmun oofoitt (evidensnivå L5). Opprinnelig indikasjon: Diabetes mellitus"
monitor_inn: "INSULIN HUMAN"
predicted_indications: ["autoimmune oophoritis", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "pancreatic agenesis", "idiopathic localized lipodystrophy"]
---

# Insulin Human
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

## Humaninsulin: Fra diabetes mellitus til autoimmun oofoitt
{: .text-alpha }

## Oppsummering i én setning

Humaninsulin er et hormon som opprinnelig brukes til behandling av diabetes mellitus.
TxGNN-modellen forutsier at det kan ha effekt ved **autoimmun oofoitt** (autoimmune oophoritis),
men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er rent beregningsbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Diabetes mellitus |
| Predikert ny indikasjon | Autoimmun oofoitt |
| TxGNN-prediksjonsscore | 0,9984 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 5 av 5) |
| Antall godkjenninger | 5 (gyldige: 5) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Data som er samlet inn for denne rapporten inneholder ikke detaljerte opplysninger om virkningsmekanisme. Basert på kjent informasjon er humaninsulin et hormon som aktiverer insulinreseptoren og styrer glukoseopptak og stoffskifte. Effekten ved diabetes mellitus er godt dokumentert.

Det finnes en mulig, men uverifisert kobling: insulinsignalering påvirker granulosaceller i eggstokken og steroidproduksjon. Dette støtter likevel ikke en immunmodulerende rolle ved autoimmun oofoitt. Tilstanden behandles vanligvis med immunsuppresjon eller hormonerstatning, og insulin har ingen etablert plass i behandlingen.

Den høye TxGNN-scoren (0,998) er en beregningsmessig prediksjon og må ikke tolkes som klinisk støtte.

### Andre predikerte indikasjoner (alle L5, Hold)

De ti øverste prediksjonene mangler alle kliniske studier og litteratur. Flere kan forklares av forvekslende sammenhenger:

| Rangering | Predikert indikasjon | Score | Vurdering |
|------|------|------|------|
| 1 | Autoimmun oofoitt | 0,9984 | Ingen etablert rolle for insulin |
| 2 | Klassisk stiff person-syndrom | 0,9981 | Forvekslet: anti-GAD65-autoimmunitet og samtidig type 1-diabetes; insulin behandler diabetesen, ikke den nevrologiske sykdommen |
| 3 | Fokalt stiff limb-syndrom | 0,9981 | Samme forvekslede sammenheng som over |
| 4 | Tiaminresponsivt dysfunksjonssyndrom | 0,9980 | Diabetes er en del av fenotypen; tiamin er sykdomsspesifikk behandling |
| 5 | Opsismodysplasi | 0,9979 | Spekulativ kobling via INPPL1 (SHIP2) i insulin/PI3K-signalveien; effektretning uklar |
| 6 | Legemiddelindusert lokalisert lipodystrofi | 0,9972 | Kjent bivirkning av injisert insulin; bør behandles som sikkerhetssignal |
| 7 | Sentrifugal lipodystrofi | 0,9970 | Fenotypeoverlapp; ingen holdepunkter for nytte |
| 8 | Trykkindusert lokalisert lipoatrofi | 0,9970 | Fenotypeoverlapp med lipoatrofi på injeksjonssteder |
| 9 | Pankreasagenesi | 0,9970 | Insulinerstatning er rasjonell, men er symptomatisk diabetesbehandling innenfor den opprinnelige indikasjonen, ikke ekte repurposing |
| 10 | Idiopatisk lokalisert lipodystrofi | 0,9968 | Fenotypelikhet; ingen støttende mekanisme |

---

## Evidens fra kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Evidens fra litteratur

Foreløpig finnes det ingen relatert litteratur.

---

## Informasjon om det norske markedet

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261201s-insulin_human-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og alle fem godkjenninger er gyldige.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-insulin_human-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000201 | Insuman | Insulin human | Diabetes Mellitus | Gyldig |
| EMEA/H/C/000427 | Actraphane | Insulin human | Diabetes Mellitus | Gyldig |
| EMEA/H/C/000428 | Mixtard | Insulin human | Diabetes Mellitus | Gyldig |
| EMEA/H/C/000441 | Insulatard | Insulin human | Diabetes Mellitus | Gyldig |
| EMEA/H/C/000442 | Protaphane | Insulin human | Diabetes Mellitus | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-insulin_human-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Actraphane (EMA-produktnummer EMEA/H/C/000427), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Actraphane er indisert til behandling av diabetes mellitus.

Kilde: [Actraphane — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/actraphane-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000427; preparatomtale oppdatert 02/02/2024; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-insulin_human-1 -->

## Sikkerhetsvurderinger

Data om advarsler og kontraindikasjoner fra preparatomtalen mangler. Se preparatomtalen for sikkerhetsinformasjon.

**Legemiddelinteraksjoner:** Interaksjonssøket er gjennomført og fant 100 registrerte interaksjoner. Blant de første 20 som er vist, er de fleste av moderat alvorlighetsgrad:

- **Moderat:** fenylefrin, acebutolol, acetazolamid, pseudoefedrin, doksycyklin, adrenalin, etinylestradiol, hydrokortison, albiglutid, salbutamol, etanol, hydroklortiazid, alogliptin, metformin, pioglitazon, østradiol, alpelisib, benazepril
- **Mindre:** hydrokortison (topisk), alklometason (topisk)

Mange av disse påvirker blodsukkeret, og hypoglykemi eller svekket glukosekontroll er derfor relevant å overvåke.

**Sikkerhetssignal knyttet til prediksjonene:** Lokal lipodystrofi og lipoatrofi er kjente bivirkninger av injisert insulin. Slike predikerte indikasjoner bør ikke tolkes som terapeutiske muligheter.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for autoimmun oofoitt er kun beregningsbasert (L5) uten kliniske studier eller litteratur, og insulin har ingen kjent immunmodulerende rolle ved tilstanden. Flere av de øvrige prediksjonene gjenspeiler forvekslende sammenhenger (samtidig diabetes) eller bivirkninger.

<!-- review:begin no-lic-20261106-insulin_human-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Flere av de øvrige prediksjonene gjenspeiler forvekslende sammenhenger (samtidig diabetes) eller bivirkninger. Produktene er dessuten alle avregistrert i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-insulin_human-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Prekliniske eller kliniske data som viser nytte ved autoimmun oofoitt
- Avklaring av administrasjonsvei og formuleringer, siden doseringsform mangler

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Produktene er dessuten alle avregistrert i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «alle/begge gyldige, markedsført» → henvisning til hurtigoversikt og tabell | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Actraphane lagt inn som sitat | Avsnitt med kilder lagt til | [Actraphane — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/actraphane-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

