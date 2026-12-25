---
layout: default
title: Ranolazine
parent: Kun modellprediksjon (L5)
nav_order: 347
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ranolazine: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD) (evidensnivå L5). Opprinnelig indikasjon: Angina pectoris"
monitor_inn: "RANOLAZINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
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

## Ranolazin: Fra angina pectoris til nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD)
{: .text-alpha }

## Oppsummering i én setning

Ranolazin er et legemiddel som opprinnelig brukes til behandling av **angina pectoris** (brystsmerter ved hjertesykdom).
TxGNN-modellen forutsier at det kan være effektivt mot **nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD)**, men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er ren modellberegning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Angina pectoris |
| Foreslått ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD) |
| TxGNN-prediksjonsscore | 0,9965 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ranolazine (uoffisiell oversettelse): «Virkningsmekanismen for ranolazins antianginøse effekter er ikke fastslått. Ranolazin har anti-iskemiske og antianginøse effekter som ikke avhenger av reduksjon i hjertefrekvens eller blodtrykk. Det påvirker ikke frekvens-trykk-produktet, et mål på myokardarbeid, ved maksimal belastning.» Engelsk originaltekst: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), versjon av 2025-01-29; hentet 2026-11-19). Ranolazin beskrives generelt som en hemmer av sen natriumstrøm (late INa) med tilleggseffekter på andre ionekanaler, men dette er ikke underbygget av de foreliggende dataene.

NSIAD er en ultrasjelden sykdom forårsaket av aktiverende mutasjoner i vasopressin V2-reseptoren (AVPR2), eller i noen tilfeller GNAS-relatert signalering. Dette gir konstant antidiurese uavhengig av vasopressin, med hyponatremi som hovedutfordring.

Det er ikke åpenbart noen sammenheng mellom hemming av sen natriumstrøm og V2-reseptorsignalering. Den høye scoren (0,9965) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Det kreves sterk mekanistisk begrunnelse før en slik kandidat kan vurderes videre.

---

## Evidens fra kliniske studier

Det er for tiden ingen relevante kliniske studier registrert.

---

## Litteraturevidens

Det er for tiden ingen relevant litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000805 | Ranexa (previously Latixa) | ranolazine | Angina Pectoris | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-ranolazine-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-ranolazine-1 -->

---

<!-- review:begin no-lsmpc-20261225-ranolazine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ranexa (previously Latixa) (EMA-produktnummer EMEA/H/C/000805), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Ranexa er indisert hos voksne som tilleggsterapi ved symptomatisk behandling av pasienter med stabil angina pectoris, som ikke er tilstrekkelig kontrollert eller som ikke tåler førstelinje-behandling mot angina (som for eksempel betablokkere og/eller kalsiumantagonister).

Kilde: [Ranexa (previously Latixa) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ranexa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000805; preparatomtale oppdatert 10/04/2024; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ranolazine-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgraf (ikke preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter ranolazin til følgende tilstander: langt QT-syndrom, familiært langt QT-syndrom, torsades de pointes, nyresykdom, pyoureter og levercirrhose. Disse bør verifiseres mot preparatomtalen.
- **Legemiddelinteraksjoner:** 100 interaksjoner er funnet totalt. Blant de 20 som er gjennomgått, er følgende klassifisert som **alvorlige (Major)**:
  - Aprepitant
  - Deksametason
  - Klaritromycin
  - Dolasetron
  - Eliglustat

  Flere interaksjoner er klassifisert som moderate (blant annet famotidin, metformin, loperamid, budesonid, kanagliflozin, dapagliflozin, empagliflozin, bisakodyl, pikosulfat, polyetylenglykol og natriumsulfat) og noen som mindre (bupropion, lorkaserin, cimetidin).

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellberegning (evidensnivå L5) uten kliniske studier eller publikasjoner, og det finnes ingen påvist mekanistisk kobling mellom ranolazin og NSIAD. I tillegg indikerer kunnskapsgrafen flere potensielle kontraindikasjoner (blant annet QT-forlengelse og nyresykdom).

<!-- review:begin no-lic-20261124b-ranolazine-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg er den eneste godkjenningen i Norge kansellert, og kunnskapsgrafen indikerer flere potensielle kontraindikasjoner (blant annet QT-forlengelse og nyresykdom).» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ranolazine-1 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank, og en mekanistisk analyse av en mulig kobling til AVPR2/GNAS-signalering
- Innhenting og gjennomgang av preparatomtale (advarsler og kontraindikasjoner), som er en blokkerende datamangel for sikkerhetsscreening
- Prekliniske data (for eksempel cellemodeller med AVPR2-mutasjoner) som kan underbygge hypotesen
- Vurdering av QT-risiko og nyrefunksjon hos en så sjelden og sårbar pasientgruppe
- Avklaring av regulatorisk status og tilgjengelighet i Norge

<!-- review:begin no-lic-20261124b-ranolazine-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av regulatorisk status og tilgjengelighet i Norge, siden godkjenningen er kansellert» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ranolazine-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-11-24 | Rettet: «I tillegg er den eneste godkjenningen i Norge kansellert, og kunnskapsgrafen indikerer flere potensielle kontraindikasjoner (blant annet QT-forlengelse og nyresykdom).» → «I tillegg indikerer kunnskapsgrafen flere potensielle kontraindikasjoner (blant annet QT-forlengelse og nyresykdom).» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Avklaring av regulatorisk status og tilgjengelighet i Norge, siden godkjenningen er kansellert» → «Avklaring av regulatorisk status og tilgjengelighet i Norge» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ranexa (previously Latixa) lagt inn som sitat | Avsnitt med kilder lagt til | [Ranexa (previously Latixa) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ranexa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

