---
layout: default
title: Prasterone
parent: Kun modellprediksjon (L5)
nav_order: 334
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Prasterone: predikert ny indikasjon Heparinkofaktor 2-mangel (heparin cofactor 2 deficiency) (evidensnivå L5). Opprinnelig indikasjon: Postmenopause"
monitor_inn: "PRASTERONE"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "severe nonproliferative diabetic retinopathy", "thrombophilia due to protein S deficiency, autosomal recessive", "scleroderma (disease)", "complement component 4a deficiency", "pseudo-von Willebrand disease", "primary release disorder of platelets"]
---

# Prasterone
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

## Prasteron: Fra postmenopause til heparinkofaktor 2-mangel
{: .text-alpha }

## Oppsummering i en setning

Prasteron (DHEA, handelsnavn Intrarosa) er et steroid-forstadium som opprinnelig ble godkjent for behandling av symptomer knyttet til postmenopause.
TxGNN-modellen forutsier at det kan ha effekt ved **heparinkofaktor 2-mangel**, men dette er en ren modellbasert prediksjon.
Det finnes **ingen kliniske studier** og **ingen publikasjoner** i dataene som er samlet inn for denne rapporten.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Postmenopause |
| Predikert ny indikasjon | Heparinkofaktor 2-mangel (heparin cofactor 2 deficiency) |
| TxGNN-prediksjonsscore | 0,9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor kan prediksjonen være rimelig?

Ifølge avsnittet «Clinical Pharmacology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Prasterone (uoffisiell oversettelse): «Prasteron er et inaktivt endogent steroid og omdannes til aktive androgener og/eller østrogener. Virkningsmekanismen til INTRAROSA hos postmenopausale kvinner med vulvovaginal atrofi er ikke fullstendig fastslått.» Engelsk originaltekst: "Prasterone is an inactive endogenous steroid and is converted into active androgens and/or estrogens. The mechanism of action of INTRAROSA in postmenopausal women with vulvar and vaginal atrophy is not fully established." ([DailyMed: Intrarosa (prasterone) prescribing information, Millicent US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ada639d4-bac0-2ad0-e053-2a95a90afce7), versjon av 2026-07-17; hentet 2026-11-19). Prasteron er et endogent steroid-forstadium (DHEA) som omdannes til androgener og østrogener i kroppen. Den opprinnelige indikasjonen er postmenopause, og det finnes ingen kjent direkte mekanistisk kobling til heparinkofaktor II (SERPIND1).

Eventuelle mekanismer er spekulative, for eksempel indirekte effekter på koagulasjon eller lipidveier via kjønnshormonsignalering. Den høye TxGNN-scoren kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Dataene viser også at en rekke andre tromboserelaterte tilstander scorer svært høyt (se tabellen under). Flere av disse reiser et sikkerhetsmessig spørsmål, siden østrogenlignende effekter generelt kan øke tromberisikoen.

### Andre predikerte indikasjoner (alle evidensnivå L5, beslutning Hold)

| Rang | Sykdom | TxGNN-score |
|------|------|------|
| 2 | Faktor 5-overskudd med spontan trombose | 0,9998 |
| 3 | Antitrombinmangel type 2 | 0,9998 |
| 4 | Trombofili | 0,9991 |
| 5 | Alvorlig ikke-proliferativ diabetisk retinopati | 0,9925 |
| 6 | Trombofili ved protein S-mangel (autosomal recessiv) | 0,9913 |
| 7 | Sklerodermi | 0,9911 |
| 8 | Komplement C4A-mangel | 0,9905 |
| 9 | Pseudo-von Willebrands sykdom | 0,9901 |
| 10 | Primær frigjøringsforstyrrelse i blodplater | 0,9901 |

---

## Kliniske studier

Det er for tiden ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er for tiden ingen relevant litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004138 | Intrarosa | prasterone | Postmenopause | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-prasterone-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Godkjenningen (innehaver: Endoceutics S.A.) er gyldig. Legemidlet er markedsført i Norge, med 1 gyldig godkjenning av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-prasterone-1 -->

---

<!-- review:begin no-lsmpc-20261225-prasterone-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Intrarosa (EMA-produktnummer EMEA/H/C/004138), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Intrarosa er indisert til behandling av vulvovaginal atrofi hos postmenopausale kvinner med moderate til kraftige symptomer.

Kilde: [Intrarosa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/intrarosa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004138; preparatomtale oppdatert 12/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-prasterone-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Én farmakologisk interaksjon er registrert. Prasteron (DHEA) virker på glysinreseptorer (alle subtyper). Det er ikke oppgitt noe interaksjonsnivå.

For øvrig sikkerhetsinformasjon, se preparatomtalen. Merk at advarsler og kontraindikasjoner fra preparatomtalen ikke er innhentet, noe som er en blokkerende datamangel for videre sikkerhetsscreening.

Fra et teoretisk ståsted kan omdanning til østrogener og androgener påvirke koagulasjonsfaktorer. Dette er særlig relevant for de predikerte trombosetilstandene, der effekten sannsynligvis er ugunstig snarere enn terapeutisk.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er utelukkende beregningsbasert (evidensnivå L5) uten støtte fra kliniske studier eller litteratur. Flere av de predikerte tilstandene er protrombotiske, og prasterons hormonelle effekter kan i verste fall forverre dem.

<!-- review:begin no-lic-20261106-prasterone-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Flere av de predikerte tilstandene er protrombotiske, og prasterons hormonelle effekter kan i verste fall forverre dem. I tillegg er legemidlet ikke lenger markedsført i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-prasterone-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende mangel)
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Systematisk litteratursøk for heparinkofaktor 2-mangel og relaterte koagulasjonstilstander
- Vurdering av tromboserisiko ved omdanning til østrogener og androgener
- Avklaring av administrasjonsvei og doseringsform for den nye indikasjonen

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er legemidlet ikke lenger markedsført i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Intrarosa (prasterone) prescribing information, Millicent US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ada639d4-bac0-2ad0-e053-2a95a90afce7) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Intrarosa lagt inn som sitat | Avsnitt med kilder lagt til | [Intrarosa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/intrarosa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

