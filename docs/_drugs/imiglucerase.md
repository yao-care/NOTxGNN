---
layout: default
title: Imiglucerase
parent: Kun modellprediksjon (L5)
nav_order: 210
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "IMIGLUCERASE"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
description: "Imiglucerase: predikert ny indikasjon Hurlers syndrom (Hurler syndrome) (evidensnivå L5). Opprinnelig indikasjon: Gaucher Disease"
---

# Imiglucerase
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

## Imiglucerase: Hurlers syndrom (Hurler syndrome)
{: .text-alpha }

## Oppsummering i én setning

Imiglucerase er en rekombinant form av enzymet beta-glukocerebrosidase og brukes som enzymerstatningsterapi. TxGNN-modellen predikerer at legemidlet kan ha effekt ved **Hurlers syndrom (Hurler syndrome)**, men det finnes **ingen kliniske studier** og bare **én generell oversiktsartikkel** om enzymerstatningsterapi, så evidensnivået er **L5**.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Gaucher Disease |
| Predikert ny indikasjon | Hurlers syndrom (Hurler syndrome) |
| TxGNN-prediksjonsscore | 0.9952 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Imiglucerase (uoffisiell oversettelse): «Gauchers sykdom kjennetegnes av mangel på β-glukocerebrosidaseaktivitet, noe som fører til opphopning av glukocerebrosid i ulike vev, inkludert lever, milt og benmarg. Mannosesukkerne på imiglukerase medierer binding til og internalisering i celler, inkludert makrofager.» Engelsk originaltekst: "Gaucher disease is characterized by a deficiency of β-glucocerebrosidase activity, which results in accumulation of glucocerebroside in various tissues including liver, spleen, and bone marrow. The mannose sugars on imiglucerase mediate binding to and internalization by cells including macrophages." ([DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38), versjon av 2026-08-27; hentet 2026-11-19). Imiglucerase er likevel et rekombinant beta-glukocerebrosidase som spalter glukocerebrosid. Hurlers syndrom (MPS I) skyldes mangel på enzymet alfa-L-iduronidase, noe som gir opphopning av glykosaminoglykaner (dermatan- og heparansulfat).

Begge sykdommene er lysosomale lagringssykdommer som behandles med enzymerstatning, og dette forklarer trolig den høye prediksjonsscoren. Enzymenes substrater er imidlertid ulike, og imiglucerase har ingen kjent aktivitet mot iduronidase-substrater. Koblingen er derfor på klassenivå (felles prinsipp om enzymerstatning), ikke en direkte mekanistisk sammenheng. Godkjent behandling for MPS I er laronidase.

---

## Evidens fra kliniske studier

Foreløpig er det ingen registrerte kliniske studier knyttet til denne indikasjonen.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Oversiktsartikkel | La Revue de médecine interne | Generell gjennomgang av enzymerstatningsterapi ved lysosomale lagringssykdommer. Omtaler utviklingen fra alglukerase til imiglukerase, men tester ikke imiglukerase ved Hurlers syndrom. |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000157 | Cerezyme | imiglucerase | Gaucher Disease | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-imiglucerase-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Cerezyme (EMA-produktnummer EMEA/H/C/000157), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Cerezyme (imiglukerase) er indisert til bruk som langsiktig enzym-erstatningsterapi hos pasienter med en bekreftet diagnose av ikke-nevronopatisk (Type 1) eller kronisk nevronopatisk (Type 3) Gaucher- sykdom som viser klinisk signifikante ikke-nevrologiske manifestasjoner av sykdommen.
> Ikke-nevrologiske manifestasjoner av Gauchers sykdom omfatter én eller flere av følgende tilstander:
> • anemi etter at andre årsaker, som jernmangel, er utelukket
> • trombocytopeni
> • skjelettsykdommer etter at andre sykdommer, som mangel på D-vitamin, er utelukket
> • hepatomegali eller splenomegali

Kilde: [Cerezyme — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/cerezyme-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000157; preparatomtale oppdatert 16/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-imiglucerase-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Én interaksjon er registrert, med miglustat (moderat alvorlighetsgrad).

Se preparatomtalen for øvrig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore og et klassenivå-argument om enzymerstatning. Ingen studier har testet imiglucerase ved Hurlers syndrom, og enzymet virker ikke på substratene som hoper seg opp ved sykdommen. Evidensnivået er L5.

**For å gå videre trengs følgende:**
- Prekliniske data som viser om imiglucerase har noen aktivitet mot relevante substrater ved MPS I
- Dokumentasjon av virkningsmekanisme
- Gjennomgang av preparatomtalen for advarsler og kontraindikasjoner
- Sammenligning med etablert behandling (laronidase) før en eventuell klinisk studie vurderes

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-12 | Tabell: Cerezyme (EMEA/H/C/000157) er godkjent, ikke tilbakekalt | Erstattet av den programgenererte lisenstabellen (tidligere: Rettet) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Cerezyme lagt inn som sitat | Avsnitt med kilder lagt til | [Cerezyme — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/cerezyme-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

