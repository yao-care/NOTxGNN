---
layout: default
title: Prasugrel
parent: Kun modellprediksjon (L5)
nav_order: 335
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Prasugrel: predikert ny indikasjon Pulmonal hypertensjon (evidensnivå L5). Opprinnelig indikasjon: Akutt koronarsyndrom, ustabil angina, hjerteinfarkt"
monitor_inn: "PRASUGREL"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
---

# Prasugrel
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

## Prasugrel: Fra akutt koronarsyndrom til pulmonal hypertensjon
{: .text-alpha }

## Oppsummering

Prasugrel er en blodplatehemmer (P2Y12-hemmer) som opprinnelig brukes ved akutt koronarsyndrom, ustabil angina og hjerteinfarkt.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **pulmonal hypertensjon**, men det finnes **ingen kliniske studier** og **ingen direkte litteratur** som støtter denne retningen.
Det mest underbygde alternativet blant de predikerte indikasjonene er **migrene (assosiert med åpen foramen ovale, PFO)**, med 2 kliniske studier og 2 publikasjoner som gir indirekte støtte.

<!-- review:begin no-lic-20261106-prasugrel-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Merk: Den eneste registrerte tillatelsen (Efient, EMEA/H/C/000984) er en sentral europeisk tillatelse og er markert som trukket tilbake.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-prasugrel-1 -->

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Akutt koronarsyndrom, ustabil angina, hjerteinfarkt |
| Predikert ny indikasjon | Pulmonal hypertensjon |
| TxGNN-prediksjonsscore | 0,9988 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (vent) |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Prasugrel (uoffisiell oversettelse): «Prasugrel er en hemmer av blodplateaktivering og -aggregering gjennom irreversibel binding av den aktive metabolitten til P2Y 12 -klassen av ADP-reseptorer på blodplater.» Engelsk originaltekst: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), versjon av 2022-09-07; hentet 2026-11-19). Basert på kjent informasjon er prasugrel en tienopyridin som hemmer P2Y12-reseptoren på blodplater og dermed reduserer blodplateaktivering og aggregasjon. Effekten er godt dokumentert ved akutt koronarsyndrom.

Ved pulmonal hypertensjon kan blodplateaktivering og mikrotrombose bidra til remodellering av lungekarene, så P2Y12-hemming er biologisk plausibelt. Det finnes imidlertid ingen direkte klinisk dokumentasjon for prasugrel ved denne tilstanden, og TxGNN-scoren er kun en modellprediksjon.

De to publikasjonene knyttet til denne prediksjonen (en kohortstudie om klopidogrel-bruk etter PCI og en COVID-19-registerstudie) omhandler ikke pulmonal hypertensjon og gir ikke relevant støtte.

### Andre predikerte indikasjoner

| Predikert indikasjon | Score | Evidensnivå | Kommentar |
|------|------|------|------|
| Migrene | 0,9988 | L5 | Indirekte støtte fra PFO-relatert litteratur; hypotesegenererende |
| Migrene med hjernestammeaura | 0,9983 | L5 | Kun indirekte evidens |
| Kyfoskoliotisk hjertesykdom, revmatoid artritt, homozygot familiær hyperkolesterolemi, hypoalfalipoproteinemi, brakydaktyli-syndaktyli-syndrom, lepra | 99,46–0,9981 | L5 | Ingen klinisk eller litteraturbasert evidens |

---

## Klinisk studieevidens

For den primære prediksjonen (pulmonal hypertensjon): For tiden er ingen relaterte kliniske studier registrert.

For den nest rangerte prediksjonen (migrene) finnes følgende studier. Ingen av dem tester prasugrel som hovedintervensjon, og de gir kun kontekst:

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT07629635](https://clinicaltrials.gov/study/NCT07629635) | Fase 3 | Rekrutterer | 32 | PFO-rettet behandling for å stoppe migrene; nevner prasugrel som en medikamentell tilnærming, men legemidlet er ikke tydelig studiens intervensjon |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | Ikke aktuelt | Avsluttet (terminert) | 7 | Transkateter-lukking av PFO med septalokkluder mot migrene; en enhetsstudie uten prasugrel |

---

## Litteraturevidens

For pulmonal hypertensjon er ingen direkte relevant litteratur funnet. De to publikasjonene som er knyttet til prediksjonen, er listet nedenfor for åpenhet, men gir ikke støtte:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Kohort | Current Medical Research and Opinion | Faktorer knyttet til bruk av og etterlevelse til klopidogrel hos pasienter med akutt koronarsyndrom etter PCI |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Kohort | Kardiologiia | Betydningen av bakgrunnsbehandling for komorbiditet for dødelig utfall ved COVID-19 (ACTIVE-registeret) |

**Litteratur for migrene (indirekte støtte):**

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Retrospektiv kohort | Neurology | Retrospektiv gjennomgang av off-label tienopyridinbehandling (klopidogrel og prasugrel) ved migrene og PFO |
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | Åpen pilotstudie | Neurology | Tikagrelor ved refraktær migrene/PFO; tienopyridiner reduserte migrenesymptomer hos noen pasienter |
| [42722054](https://pubmed.ncbi.nlm.nih.gov/42722054/) | 2026 | Preklinisk (dyrestudie) | European Journal of Pharmacology | Prasugrel viste nevrobeskyttende effekt i en musemodell for epilepsi (PTZ-kindling); ikke en migrenemodell |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000984 | Efient | prasugrel | Acute Coronary Syndrome; Angina, Unstable; Myocardial Infarction | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-prasugrel-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Efient (EMA-produktnummer EMEA/H/C/000984), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Efient gitt samtidig med acetylsalisylsyre (ASA) er indisert for forebygging av aterotrombotiske hendelser hos voksne pasienter med akutt koronarsyndrom (dvs. ustabil angina, hjerteinfarkt uten ST- segmentelevasjon \[UA/NSTEMI\] eller hjerteinfarkt med ST-segmentelevasjon \[STEMI\]) som gjennomgår primær eller forsinket perkutan koronarintervensjon (PCI).
> For ytterligere informasjon henvises til pkt. 5.1.

Kilde: [Efient — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/efient-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000984; preparatomtale oppdatert 13/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-prasugrel-1 -->

## Sikkerhetsvurderinger

Data fra pakningsvedlegget (advarsler og kontraindikasjoner) er ikke tilgjengelig. Se pakningsvedlegget for sikkerhetsinformasjon.

**Kontraindikasjoner fra kunnskapsgraf (ikke fra preparatomtale):**
Kunnskapsgrafen (PrimeKG) knytter prasugrel til følgende tilstander: leversvikt, hypotensive tilstander, blodkoagulasjonssykdom, hjerneslag, cerebrovaskulær sykdom, hjerneinfarkt, skade, trombocytopenisk purpura, intrakraniell blødning, transitorisk iskemisk anfall og vertebrobasilær insuffisiens. Dette er modellbaserte koblinger og må verifiseres mot offisiell produktinformasjon.

**Legemiddelinteraksjoner (100 registrerte; utvalg):**
- **Alvorlig (Major):** deferasirox, ibritumomab tiuxetan
- **Moderat:** acetylsalisylsyre, morfin, opium, fenfluramin, deksfenfluramin, sibutramin
- **Mindre:** blant annet protonpumpehemmere (omeprazol, pantoprazol, esomeprazol m.fl.), H2-blokkere (famotidin, ranitidin, cimetidin, nizatidin) og bupropion

Prasugrel har en blødningsrisiko som er særlig relevant ved samtidig bruk av andre legemidler som påvirker hemostasen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
For pulmonal hypertensjon er prediksjonen utelukkende modellbasert (L5), uten kliniske studier eller direkte litteratur. I tillegg mangler viktige sikkerhetsdata. Migrene (PFO-assosiert) er den mest lovende sekundære retningen (L3), men evidensen er hypotesegenererende og de registrerte studiene tester ikke prasugrel.

<!-- review:begin no-lic-20261201s-prasugrel-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «I tillegg er prasugrel markedsført i Norge (1 gyldig tillatelse av 1), men viktige sikkerhetsdata mangler.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-prasugrel-1 -->

**For å gå videre kreves følgende:**
- Innhenting og gjennomgang av pakningsvedlegg (advarsler og kontraindikasjoner), som er en blokkerende datamangel
- Data om virkningsmekanisme (MOA) fra DrugBank
- Prekliniske eller eksplorative kliniske data for prasugrel ved pulmonal hypertensjon
- For migrene: en randomisert, kontrollert studie som faktisk tester prasugrel (eller P2Y12-hemmere) hos pasienter med PFO-assosiert migrene
- Vurdering av blødningsrisiko og en overvåkingsplan for aktuelle pasientgrupper
- Avklaring av regulatorisk status

<!-- review:begin no-lic-20261106-prasugrel-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status, siden den eneste tillatelsen er trukket tilbake» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-prasugrel-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Merk: Den eneste registrerte tillatelsen (Efient, EMEA/H/C/000984) er en sentral europeisk tillatelse og er markert som trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden den eneste tillatelsen er trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-01 | «markedsført (1 av 1), sikkerhetsdata mangler» → sikkerhetsdata mangler | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Efient lagt inn som sitat | Avsnitt med kilder lagt til | [Efient — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/efient-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

