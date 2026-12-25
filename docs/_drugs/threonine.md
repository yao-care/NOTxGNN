---
layout: default
title: Threonine
parent: Kun modellprediksjon (L5)
nav_order: 415
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Threonine: predikert ny indikasjon Gastroparese (evidensnivå L5). Sentrale EU-godkjenninger (EMA): 1 (gyldige: 1)"
monitor_inn: "threonine"
predicted_indications: ["gastroparesis (disease)"]
---

# Threonine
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

## Treonin: Fra lønnesirupsykdom (MSUD) til gastroparese
{: .text-alpha }

## Ettsetningssammendrag

Treonin er en essensiell aminosyre som er godkjent (Maapliv) for behandling av lønnesirupsykdom (Maple Syrup Urine Disease).
TxGNN-modellen predikerer at den kan ha effekt ved **gastroparese**, men for øyeblikket finnes **ingen kliniske studier** og **ingen publikasjoner** i de innhentede dataene som støtter denne retningen. Prediksjonen er kun modellbasert.

<!-- review:begin no-lic-20261201y-threonine-3 -->

> **Kontrollmerknad (2026-12-01)**: Den opprinnelige indikasjonen som nevnes her, gjelder et flerkomponentpreparat (Maapliv) der Threonine bare er én komponent, og er ikke en godkjent indikasjon for virkestoffet selv (se hurtigoversikten). Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201y-threonine-3 -->

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke registrert i de lokale dataene |
| Predikert ny indikasjon | Gastroparese |
| TxGNN-prediksjonsskår | 0,9932 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

<!-- review:begin no-lic-20261201y-threonine-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Opprinnelig indikasjon / Maple Syrup Urine Disease (lønnesirupsykdom)» Den tidligere teksten var indikasjonen for et flerkomponentpreparat (Maapliv) der Threonine bare er én av komponentene; de lokale dataene har ikke et eget preparat av dette virkestoffet med indikasjonstekst. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201y-threonine-1 -->

---

## Hvorfor er denne prediksjonen rimelig?

Detaljerte data om virkningsmekanisme er foreløpig ikke tilgjengelige. Treonin er en essensiell aminosyre og forløper for blant annet glycin og slimstoffer (mucin). Effekten ved lønnesirupsykdom er dokumentert for den opprinnelige indikasjonen, men en mekanistisk kobling til gastroparese kan ikke etableres ut fra de tilgjengelige dataene.

Den eneste støtten er den høye TxGNN-skåren (0,9932). Skåren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Gastroparese skyldes typisk tap av interstitielle Cajal-celler, dysfunksjon i enteriske nerver eller svekket vagusfunksjon. Ingen av disse mekanismene kan knyttes til treonin ut fra dataene. Enhver kobling til mage-tarm-motilitet eller slimhinnefunksjon ville være spekulativ. Den opprinnelige indikasjonen (lønnesirupsykdom, en metabolsk sykdom) har heller ingen åpenbar sammenheng med mage-tarm-motilitet.

---

## Kliniske studier

Det er foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det foreligger foreløpig ingen relatert litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydrate,L-histi… | Maple Syrup Urine Disease | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-threonine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Maapliv (EMA-produktnummer EMEA/H/C/005557), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Maapliv er indisert til behandling av maple syrup urine disease (MSUD) som forekommer med en akutt episode med dekompensering hos pasienter fra fødselen som ikke kan få en oral og enteral forgrenet aminosyrefri (BCAA-fri) formulering.

Kilde: [Maapliv — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/maapliv-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005557; preparatomtale oppdatert 30/09/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-threonine-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (ikke fra preparatomtale):** Kunnskapsgrafen (PrimeKG) har kontraindikasjonskoblinger mellom treonin og **fenylketonuri** og **forstyrrelser i fenylalaninmetabolismen**. Dette er en modellbasert indikasjon og må verifiseres mot preparatomtalen.

Det er ikke funnet noen kjente legemiddelinteraksjoner i de innhentede dataene. Ut over dette henvises det til preparatomtalen for sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for gastroparese bygger utelukkende på en modellskår (evidensnivå L5), uten kliniske studier, litteratur eller en påviselig mekanistisk kobling. I tillegg mangler sikkerhetsdata fra preparatomtalen.

<!-- review:begin no-lic-20261124b-threonine-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg er den eneste norske godkjenningen kansellert, og sikkerhetsdata fra preparatomtalen mangler.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-threonine-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende mangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Prekliniske eller mekanistiske studier som kan knytte treonin til mage-tarm-motilitet
- Avklaring av kontraindikasjonssignalet knyttet til fenylketonuri og forstyrrelser i fenylalaninmetabolismen
- Vurdering av administrasjonsvei og doseringsform for den nye indikasjonen

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-24 | Rettet: «I tillegg er den eneste norske godkjenningen kansellert, og sikkerhetsdata fra preparatomtalen mangler.» → «I tillegg mangler sikkerhetsdata fra preparatomtalen.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | Opprinnelig indikasjon: «Maple Syrup Urine Disease (lønnesirupsyk» → «Ikke registrert i de lokale dataene» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | description: «Maple Syrup Urine Disease (lønnesirupsyk» → «Ikke registrert i de lokale dataene» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | note: Treonin er en essensiell aminosyre som e | Merknad lagt til | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Maapliv lagt inn som sitat | Avsnitt med kilder lagt til | [Maapliv — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/maapliv-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

