---
layout: default
title: Rasburicase
parent: Kun modellprediksjon (L5)
nav_order: 349
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Rasburicase: predikert ny indikasjon Renal hypourikemi (evidensnivå L5). Opprinnelig indikasjon: Hyperurikemi"
monitor_inn: "RASBURICASE"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "hepatoportal sclerosis", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "hepatopulmonary syndrome", "idiopathic copper-associated cirrhosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburikase: Fra hyperurikemi til renal hypourikemi
{: .text-alpha }

## Oppsummering i én setning

Rasburikase er et rekombinant urat-oksidaseenzym som opprinnelig ble brukt mot **hyperurikemi**. TxGNN-modellen predikerer at det kan være effektivt ved **renal hypourikemi**, men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne retningen. Prediksjonen er sannsynligvis et grafbasert artefakt og ikke et reelt terapeutisk signal.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hyperurikemi |
| Predikert ny indikasjon | Renal hypourikemi |
| TxGNN-prediksjonsscore | 0,9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Rasburicase (uoffisiell oversettelse): «Hos mennesker er urinsyre det siste trinnet i den katabolske nedbrytningsveien for puriner. Rasburikase katalyserer enzymatisk oksidasjon av tungt løselig urinsyre til en inaktiv og mer løselig metabolitt (allantoin).» Engelsk originaltekst: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), versjon av 2026-07-30; hentet 2026-11-19). Basert på kjent informasjon er rasburikase et urat-oksidaseenzym som omdanner urinsyre til allantoin og dermed senker serumnivået av urinsyre. Effekten ved hyperurikemi, særlig i forbindelse med tumorlysesyndrom, er godt etablert.

Renal hypourikemi er imidlertid allerede en tilstand med lav serumurinsyre, forårsaket av defekt renal reabsorpsjon av urat (for eksempel varianter i SLC22A12/URAT1 eller SLC2A9). Ytterligere nedbryting av urinsyre gir ingen terapeutisk begrunnelse og kan være skadelig. Den høye scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens, og ikke en reell behandlingseffekt.

Også de øvrige ni predikerte indikasjonene (blant annet delvis HGPRT-mangel, hepatisk porfyri, hepatoportal sklerose, portvenetrombose, hepatopulmonalt syndrom, renal tubulær acidose og forstyrrelser i fenylalaninstoffskiftet) mangler både klinisk evidens og biologisk plausibilitet. Flere av dem har identiske scorer. Scorene kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Alle er vurdert til evidensnivå L5 og «Hold».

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
| EMEA/H/C/000331 | Fasturtec | rasburicase | Hyperuricemia | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-rasburicase-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Tillatelsen har status gyldig. Legemidlet er markedsført, med 1 gyldig tillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-rasburicase-1 -->

---

<!-- review:begin no-lsmpc-20261225-rasburicase-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Fasturtec (EMA-produktnummer EMEA/H/C/000331), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling og profylakse mot akutt hyperurikemi, i den hensikt å forhindre akutt nyresvikt, hos voksne, barn og ungdom (0-17 år) med hematologisk malignitet med høy tumorbelastning og risiko for en rask nedbrytning eller krymping av tumor ved initiering av kjemoterapi.

Kilde: [Fasturtec — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/fasturtec-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000331; preparatomtale oppdatert 12/08/2024; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-rasburicase-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Totalt 13 interaksjoner er identifisert.
  - **Alvorlige (Major)**: prilokain og salpetersyrling (nitrous acid).
  - **Moderate**: tetrakain (oftalmisk og topikal), lidokain (topikal og oftalmisk), benzokain (topikal), kokain (topikal og nasal), proparakain (oftalmisk), oksybuprokain (oftalmisk), cinkokain (topikal) og idelalisib.
- **Andre sikkerhetshensyn knyttet til prediksjonene**: Rasburikase er immunogent og har begrenset bruk ved gjentatt dosering. Det er også risiko for hemolyse og methemoglobinemi, særlig ved G6PD-mangel. Dette er en særlig bekymring ved metabolske og leversykdommer.

Se preparatomtalen for øvrig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen om renal hypourikemi mangler både klinisk evidens og mekanistisk støtte, og ytterligere senking av urinsyre er biologisk uhensiktsmessig ved en tilstand som allerede kjennetegnes av lav urinsyre.

<!-- review:begin no-lic-20261106-rasburicase-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Prediksjonen om renal hypourikemi mangler både klinisk evidens og mekanistisk støtte, og ytterligere senking av urinsyre er biologisk uhensiktsmessig ved en tilstand som allerede kjennetegnes av lav urinsyre. Produktet er dessuten avregistrert i Norge.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-rasburicase-1 -->

**For å gå videre kreves følgende:**
- Innhenting og analyse av preparatomtale (advarsler og kontraindikasjoner), da dette er en blokkerende datamangel for sikkerhetsscreening
- Data om virkningsmekanisme (MOA) fra DrugBank
- Biologisk eller prekliniske data som kan underbygge en reell sammenheng med noen av de predikerte indikasjonene
- Avklaring av regulatorisk status og tilgjengelighet i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Produktet er dessuten avregistrert i Norge» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-01 | «… gyldig …, markedsført» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Fasturtec lagt inn som sitat | Avsnitt med kilder lagt til | [Fasturtec — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/fasturtec-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

