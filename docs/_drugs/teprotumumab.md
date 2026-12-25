---
layout: default
title: Teprotumumab
parent: Kun modellprediksjon (L5)
nav_order: 411
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Teprotumumab: predikert ny indikasjon Monosomi X (evidensnivå L5). Opprinnelig indikasjon: Graves oftalmopati"
monitor_inn: "TEPROTUMUMAB"
predicted_indications: ["monosomy X", "esophageal varices with bleeding", "esophageal varices without bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
---

# Teprotumumab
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

## Teprotumumab: Fra Graves oftalmopati til monosomi X
{: .text-alpha }

## Oppsummering i én setning

Teprotumumab er et monoklonalt antistoff som hemmer IGF-1R, og som opprinnelig brukes til behandling av Graves oftalmopati (tyreoideaassosiert øyesykdom).
TxGNN-modellen predikerer at det kan være effektivt ved **monosomi X** (Turners syndrom), men prediksjonen er rent beregningsbasert: det finnes **0 kliniske studier** og **0 publikasjoner** som støtter den.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Graves oftalmopati |
| Predikert ny indikasjon | Monosomi X |
| TxGNN-prediksjonsscore | 0,9979 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

De data som er samlet inn for denne rapporten, inneholder ingen detaljerte opplysninger om virkningsmekanisme. Basert på kjent informasjon er teprotumumab et IGF-1R-hemmende monoklonalt antistoff. Effekten ved Graves oftalmopati er dokumentert, og mekanistisk er den knyttet til blokkering av IGF-1R-signalering i orbitalt vev.

Den høye scoren (0,9979) gir i seg selv ikke biologisk støtte. Turners syndrom er en kromosomavvik-lidelse, og det er ikke funnet noen plausibel mekanistisk kobling til IGF-1R-hemming. Tvert imot kan hemming av IGF-1-aksen virke mot sin hensikt, siden støtte til veksthormon/IGF-1-aksen er en standard del av behandlingen av Turners syndrom. Scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

De øvrige topp-10-prediksjonene har samme svakhet. De omfatter øsofagusvaricer (med og uten blødning), blandet gonadal dysgenesi, mitokondriell oksidativ fosforyleringsforstyrrelse, Turner-syndrom med strukturelle X-kromosomavvik, mosaikk-monosomi X, kjønnskromosomale utviklingsforstyrrelser, varikøs sykdom og X-kromosomtallsavvik. For ingen av dem finnes kliniske studier eller litteratur. Flere av dem tilhører samme X-kromosomklynge og er trolig innbyrdes redundante.

---

## Klinisk studieevidens

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig finnes det ingen relatert litteratur.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/006396 | Tepezza | teprotumumab | Graves Ophthalmopathy | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-teprotumumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, med 1 gyldig godkjenning av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-teprotumumab-1 -->

---

<!-- review:begin no-lsmpc-20261225-teprotumumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Tepezza (EMA-produktnummer EMEA/H/C/006396), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> TEPEZZA er indisert til voksne til behandling av moderat til alvorlig endokrin oftalmopati (EO).

Kilde: [Tepezza — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tepezza-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/006396; preparatomtale oppdatert 25/03/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-teprotumumab-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner:** Det er funnet 45 registrerte interaksjoner. Alle de 20 som er oppført i datasettet, er klassifisert som moderate, og de gjelder i hovedsak antidiabetika:
- **Biguanider og tiazolidindioner:** metformin, pioglitazon
- **Sulfonylurea:** klorpropamid, glimepirid, glipizid, glibenklamid, acetoheksamid
- **SGLT2-hemmere:** kanagliflozin, dapagliflozin, empagliflozin, ertugliflozin
- **DPP-4-hemmere:** alogliptin, linagliptin, saksagliptin
- **GLP-1-agonister:** albiglutid, dulaglutid, semaglutid, eksenatid
- **Andre:** akarbose, humant insulin

Praktisk betyr dette at blodsukkerkontroll bør følges nøye hos pasienter med diabetes.

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner), se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene er rent beregningsbaserte (L5) uten kliniske studier eller litteratur, og ingen plausibel mekanisme støtter IGF-1R-hemming ved monosomi X. IGF-1-hemming kan dessuten stå i motsetning til etablert behandling av Turners syndrom.

<!-- review:begin no-lic-20261201s-teprotumumab-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge (1 gyldig godkjenning av 1), og IGF-1-hemming kan stå i motsetning til etablert behandling av Turners syndrom.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-teprotumumab-2 -->

**For å gå videre kreves følgende:**
- Detaljerte data om virkningsmekanisme (MOA)
- Preparatomtale med advarsler og kontraindikasjoner, som er nødvendig før sikkerhetsscreening kan gjennomføres
- Prekliniske eller mekanistiske studier som viser en biologisk kobling mellom IGF-1R-hemming og monosomi X
- Gjennomgang av litteratur og studieregistre for å bekrefte at det ikke finnes uregistrert evidens
- Vurdering av om en ny norsk markedsføringstillatelse er aktuell

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført (1 av 1), og IGF-1-hemming …» → bare IGF-1-hemming | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Tepezza lagt inn som sitat | Avsnitt med kilder lagt til | [Tepezza — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tepezza-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

