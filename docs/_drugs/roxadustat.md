---
layout: default
title: Roxadustat
parent: Kun modellprediksjon (L5)
nav_order: 370
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Roxadustat: predikert ny indikasjon Tørrøyesyndrom (dry eye syndrome) (evidensnivå L5). Opprinnelig indikasjon: Anemi"
monitor_inn: "ROXADUSTAT"
predicted_indications: ["dry eye syndrome", "bone Paget disease", "dentinogenesis imperfecta", "squamous cell carcinoma"]
---

# Roxadustat
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Roxadustat: Fra anemi ved kronisk nyresvikt til tørrøyesyndrom
{: .text-alpha }

## Oppsummering

Roxadustat er en HIF-prolylhydroksylasehemmer som opprinnelig er godkjent for behandling av anemi ved kronisk nyresvikt.
TxGNN-modellen predikerer at legemidlet kan være effektivt mot **tørrøyesyndrom (dry eye syndrome)**,
men det finnes foreløpig **ingen registrerte kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen bygger kun på modellberegning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Anemi; kronisk nyresvikt |
| Predikert ny indikasjon | Tørrøyesyndrom (dry eye syndrome) |
| TxGNN-prediksjonsscore | 0,9951 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall autorisasjoner | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Roxadustat (uoffisiell oversettelse): «Hypoksiinduserbar faktor-prolylhydroksylasehemmer». Engelsk originaltekst: "Hypoxia-inducible factor prolyl hydroxylase inhibitor" ([ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329), CC BY-SA 3.0; hentet 2026-11-19). Basert på kjent informasjon er roxadustat en HIF-prolylhydroksylasehemmer (HIF-PH) som stabiliserer HIF-alfa. Data om legemidlets mål viser interaksjon med EGLN2 (egl-9 family hypoxia inducible factor 2). Effekten ved anemi ved kronisk nyresvikt er dokumentert, og EMA godkjente legemidlet for denne indikasjonen i august 2021.

Den mulige koblingen til tørrøyesyndrom er at HIF-aktivering kan påvirke hornhinnens og konjunktivas epitelrespons på hypoksi, betennelse og sårheling. Denne koblingen er **spekulativ**. Det er heller ikke dokumentert likhet mellom den opprinnelige og den nye indikasjonen. Systemisk HIF-stabilisering medfører dessuten teoretiske risikoer, for eksempel økt angiogenese, som må vurderes før okulær bruk.

### Andre prediksjoner fra modellen

Modellen predikerte også tre andre indikasjoner, alle med evidensnivå L5 og anbefalingen Hold:

| Predikert indikasjon | TxGNN-score | Kommentar |
|------|------|------|
| Pagets sykdom i skjelettet | 0,9912 | HIF-signalering påvirker beinomsetning, men effekten er blandet (både anabol og pro-osteoklastisk). Ingen studier. |
| Dentinogenesis imperfecta | 0,9906 | Genetisk sykdom (vanligvis DSPP-mutasjoner). Ingen tydelig mekanistisk vei. Prediksjonen kan gjenspeile nettverksnærhet. |
| Plateepitelkarsinom | 0,9902 | HIF-aktivering knyttes til tumorprogresjon, angiogenese og behandlingsresistens. Retningen på prediksjonen er tvilsom, og legemidlet kan være skadelig. |

---

## Klinisk studieevidens

Det finnes for tiden ingen relaterte kliniske studier registrert for tørrøyesyndrom.

---

## Litteraturevidens

Det finnes for tiden ingen relevant litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004871 | Evrenzo | roxadustat | Anemia; Kidney Failure, Chronic | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-roxadustat-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Autorisasjonen (innehaver: Astellas Pharma Europe B.V.) har status **gyldig**. Preparatet er markedsført, og 1 av 1 autorisasjoner er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-roxadustat-1 -->

---

<!-- review:begin no-lsmpc-20261225-roxadustat-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Evrenzo (EMA-produktnummer EMEA/H/C/004871), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Evrenzo er indisert for behandling av voksne pasienter med symptomatisk anemi som er assosiert med kronisk nyresykdom (CKD).

Kilde: [Evrenzo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/evrenzo-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004871; preparatomtale oppdatert 12/05/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-roxadustat-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Interaksjonssøket er gjennomført og ga én farmakologisk oppføring: roxadustat hemmer HIF-prolylhydroksylaser, blant annet EGLN2. Dette er en målinteraksjon, ikke en klinisk legemiddelinteraksjon, og det er ikke oppgitt alvorlighetsgrad.
- **Teoretiske risikoer ved ny bruk**: Systemisk HIF-stabilisering kan fremme angiogenese og potensielt tumorvekst. For ny bruk ved plateepitelkarsinom kreves en grundig sikkerhetsvurdering med tanke på malignitetsrisiko.

Se preparatomtalen (SPC) for fullstendig sikkerhetsinformasjon om advarsler og kontraindikasjoner, da disse ikke inngår i de sammenstilte dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for tørrøyesyndrom bygger utelukkende på modellscore (evidensnivå L5), uten kliniske studier eller publikasjoner. Mekanismedata mangler. Sikkerhetsdata fra preparatomtalen mangler også, noe som hindrer videre sikkerhetsscreening.

<!-- review:begin no-lic-20261201s-roxadustat-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Mekanismedata mangler, og preparatet er markedsført i Norge med 1 gyldig markedsføringstillatelse.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-roxadustat-2 -->

**For å gå videre kreves følgende:**
- Hente og analysere preparatomtalen (advarsler og kontraindikasjoner) fra regulatoriske kilder
- Fullstendige data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Prekliniske data om HIF-stabilisering i hornhinne og konjunktiva, inkludert vurdering av angiogenese
- Vurdering av administrasjonsvei (lokal øyeadministrasjon versus systemisk bruk)

<!-- review:begin no-lic-20261112-roxadustat-1 -->

> **Kontrollrettelse (2026-11-12)**: Opprinnelig sto det: «Vurdering av administrasjonsvei (lokal øyeadministrasjon versus systemisk bruk) / Avklaring av markedsstatus og tilgjengelighet i Norge, siden eneste autorisasjon er trukket» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-09). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261112-roxadustat-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-12 | Fjernet: «Avklaring av markedsstatus og tilgjengelighet i Norge, siden eneste autorisasjon er trukket» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL2338329 (roxadustat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2338329) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «mekanismedata mangler, og markedsført med 1» → mekanismedata mangler | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Evrenzo lagt inn som sitat | Avsnitt med kilder lagt til | [Evrenzo — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/evrenzo-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

