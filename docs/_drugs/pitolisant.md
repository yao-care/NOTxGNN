---
layout: default
title: Pitolisant
parent: Kun modellprediksjon (L5)
nav_order: 329
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Pitolisant: predikert ny indikasjon Insomni (evidensnivå L5). Opprinnelig indikasjon: Obstruktiv søvnapné (Ozawade)"
monitor_inn: "PITOLISANT"
predicted_indications: ["insomnia (disease)", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome"]
---

# Pitolisant
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **3** stk.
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

## Pitolisant: Fra narkolepsi og obstruktiv søvnapné til insomni
{: .text-alpha }

## Oppsummering i en setning

Pitolisant er en selektiv histamin H3-reseptor-antagonist/invers agonist, opprinnelig brukt til behandling av **narkolepsi** og **obstruktiv søvnapné** (overdreven søvnighet på dagtid).
TxGNN-modellen forutsier at legemidlet kan være effektivt mot **insomni**, men prediksjonen er sannsynligvis en grafartefakt.
Det finnes **ingen registrerte kliniske studier** og **ingen publikasjoner som direkte undersøker insomni**. Mekanismen tyder snarere på et sikkerhetssignal enn på effekt.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Obstruktiv søvnapné (Ozawade); narkolepsi (Wakix) |
| Predikert ny indikasjon | Insomni |
| TxGNN-prediksjonsscore | 0.9971 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Antall tillatelser | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Pitolisant blokkerer histamin H3-autoreseptorer og øker dermed frigjøringen av histamin i hjernen, noe som fremmer våkenhet. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pitolisant (uoffisiell oversettelse): «Virkningsmekanismen til pitolisant ved uttalt søvnighet på dagtid (EDS) eller katapleksi hos pasienter fra 6 år med narkolepsi er uklar. Effekten kan imidlertid være mediert gjennom dets aktivitet som antagonist/invers agonist ved histamin-3 (H3)-reseptorer.» Engelsk originaltekst: "The mechanism of action of pitolisant in excessive daytime sleepiness (EDS) or cataplexy in patients 6 years and older with narcolepsy is unclear. However, its efficacy could be mediated through its activity as an antagonist/inverse agonist at histamine-3 (H3) receptors." ([DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e), versjon av 2026-02-13; hentet 2026-11-19).

Narkolepsi og obstruktiv søvnapné behandles med pitolisant for å redusere søvnighet. Insomni er det motsatte problemet: pasientene har for lite søvn og for høy våkenhet. Økt histaminerg aktivitet kan i teorien forverre insomni.

Den høye TxGNN-scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Det er derfor mer rimelig å forvente et sikkerhetssignal (forverret søvn) enn effekt.

---

## Evidens fra kliniske studier

Foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Ingen av publikasjonene undersøker insomni direkte. De gjelder pitolisant ved de opprinnelige indikasjonene, og belyser kun bakgrunnen.

<!-- review:begin no-lic-20261106-pitolisant-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Begge tillatelsene er europeiske sentrale markedsføringstillatelser (EMA) og er registrert som avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pitolisant-1 -->

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [31917607](https://pubmed.ncbi.nlm.nih.gov/31917607/) | 2020 | RCT | Am J Respir Crit Care Med | Pitolisant mot søvnighet på dagtid ved moderat til alvorlig obstruktiv søvnapné hos pasienter som avslår CPAP |
| [33121980](https://pubmed.ncbi.nlm.nih.gov/33121980/) | 2021 | RCT | Chest | Pitolisant mot gjenværende søvnighet hos søvnapnépasienter som følger CPAP-behandling |
| [36931805](https://pubmed.ncbi.nlm.nih.gov/36931805/) | 2023 | RCT | Lancet Neurology | Fase 3-studie av sikkerhet og effekt hos barn ≥6 år med narkolepsi med eller uten katapleksi |
| [36169322](https://pubmed.ncbi.nlm.nih.gov/36169322/) | 2022 | Kohort | Revista de neurologia | WAKE-studien: erfaringer fra klinisk praksis hos pasienter med type 1-narkolepsi som ikke responderte på tidligere behandling |
| [41588264](https://pubmed.ncbi.nlm.nih.gov/41588264/) | 2026 | Kohort | Neurological Sciences | Retrospektiv studie av 40 kinesiske barn med narkolepsi behandlet med pitolisant |
| [30214155](https://pubmed.ncbi.nlm.nih.gov/30214155/) | 2018 | Oversikt | Drug Des Devel Ther | Profil av pitolisant ved narkolepsi: utvikling og plass i behandlingen |
| [34521328](https://pubmed.ncbi.nlm.nih.gov/34521328/) | 2022 | Oversikt | Curr Neuropharmacol | Endringer i det histaminerge systemet ved nevropsykiatriske lidelser og mulige behandlingskonsekvenser |
| [42525367](https://pubmed.ncbi.nlm.nih.gov/42525367/) | 2026 | Oversikt | Neurol Ther | Nåværende og nye behandlinger av søvnforstyrrelser hos barn |
| [34225942](https://pubmed.ncbi.nlm.nih.gov/34225942/) | 2021 | Oversikt | Handb Clin Neurol | Histaminreseptorer, agonister og antagonister ved helse og sykdom |
| [22356925](https://pubmed.ncbi.nlm.nih.gov/22356925/) | 2012 | Oversikt | Clin Neuropharmacol | Pitolisant som alternativt stimulerende middel ved narkolepsi-katapleksi hos ungdom |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002616 | Wakix | pitolisant | Narcolepsy | Gyldig |
| EMEA/H/C/005117 | Ozawade | pitolisant | Sleep Apnea, Obstructive | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-pitolisant-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ozawade (EMA-produktnummer EMEA/H/C/005117), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Ozawade er indisert for å forbedre våkenhet og redusere overdreven søvnighet på dagtid (EDS) hos voksne pasienter med obstruktiv søvnapné (OSA) hvis EDS ikke har blitt tilfredsstillende behandlet av, eller ikke har blitt tolerert av primærbehandling for OSA, for eksempel kontinuerlig positivt luftveistrykk ( CPAP).

Kilde: [Ozawade — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ozawade-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005117; preparatomtale oppdatert 06/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pitolisant-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det er registrert 100 mulige interaksjoner. Blant de 20 som er gjennomgått, er to klassifisert som **alvorlige (Major)**:
  - Bupropion
  - Dolasetron
- Flere interaksjoner er klassifisert som **moderate**, blant annet med kortikosteroider (hydrokortison, deksametason, betametason, triamcinolon, budesonid), cimetidin, famotidin, klaritromycin, metformin, morfin, acetylsalisylsyre, loperamid, empagliflozin, eliglustat og metylnaltrekson.
- **Teoretisk risiko ved insomni**: Wake-fremmende H3-blokade kan forverre søvnløshet.

For advarsler og kontraindikasjoner, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for insomni mangler både kliniske studier og direkte litteratur, og virkningsmekanismen (økt våkenhet) går i motsatt retning av det insomni krever. Den høye scoren er mest sannsynlig en grafartefakt.

<!-- review:begin no-lic-20261106-pitolisant-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Den høye scoren er mest sannsynlig en grafartefakt. I tillegg er begge norske tillatelser avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pitolisant-2 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra legemiddeldatabasen
- Advarsler og kontraindikasjoner fra preparatomtalen
- Prekliniske eller eksplorative data som kan forklare en eventuell nytte ved insomni
- Sikkerhetsvurdering av risikoen for forverret søvn
- Avklaring av markedsstatus i Norge

<!-- review:begin no-lic-20261106-pitolisant-3 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus i Norge, siden begge tillatelsene er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pitolisant-3 -->

---

## Øvrige predikerte indikasjoner (kort)

| Rangering | Sykdom | TxGNN-score | Evidensnivå | Anbefaling | Kommentar |
|------|------|------|------|------|------|
| 2 | Aktivitets- og oppmerksomhetsforstyrrelse (ADHD) | 0,9936 | L5 | Forskningsspørsmål | H3-antagonisme øker frigjøring av acetylkolin, noradrenalin og dopamin i prefrontal cortex, noe som gir et plausibelt grunnlag for effekt på oppmerksomhet. Litteraturen består kun av oversikter, og tidligere kliniske H3-studier ved ADHD har vært skuffende. Ingen registrerte kliniske studier. |
| 3 | Faciodigitogenitalt syndrom (Aarskog-Scott) | 0,9929 | L5 | Hold | Ingen identifiserbar mekanistisk kobling, ingen publikasjoner og ingen kliniske studier. Prediksjonen er kun modellbasert. |

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Begge tillatelsene er europeiske sentrale markedsføringstillatelser (EMA) og er registrert som avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «I tillegg er begge norske tillatelser avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden begge tillatelsene er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ozawade lagt inn som sitat | Avsnitt med kilder lagt til | [Ozawade — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ozawade-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

