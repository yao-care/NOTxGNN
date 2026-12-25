---
layout: default
title: Panitumumab
parent: Kun modellprediksjon (L5)
nav_order: 309
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Panitumumab: predikert ny indikasjon Legemiddelindusert osteoporose (evidensnivå L5). Opprinnelig indikasjon: Kolorektal kreft (Colorectal Neoplasms)"
monitor_inn: "PANITUMUMAB"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy"]
---

# Panitumumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **2** stk.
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

## Panitumumab: Fra kolorektal kreft til legemiddelindusert osteoporose
{: .text-alpha }

## Oppsummering i én setning

Panitumumab er et monoklonalt antistoff mot EGFR som opprinnelig brukes mot kolorektal kreft.
TxGNN-modellen forutsier at det kan være effektivt mot **legemiddelindusert osteoporose**, men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er ren modellberegning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Kolorektal kreft (Colorectal Neoplasms) |
| Foreslått ny indikasjon | Legemiddelindusert osteoporose |
| TxGNN-prediksjonsscore | 0.9913 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Panitumumab (uoffisiell oversettelse): «EGFR er et transmembrant glykoprotein som tilhører en underfamilie av type I-reseptortyrosinkinaser, inkludert EGFR, HER2, HER3 og HER4. EGFR uttrykkes konstitutivt i normalt epitelvev, inkludert huden og hårfolliklene. […] Panitumumab bindes spesifikt til EGFR på både normale celler og tumorceller, og hemmer kompetitivt bindingen av ligander for EGFR.» Engelsk originaltekst: "The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. […] Panitumumab binds specifically to EGFR on both normal and tumor cells, and competitively inhibits the binding of ligands for EGFR." ([DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2), versjon av 2026-06-23; hentet 2026-11-19). Basert på kjent informasjon er panitumumab et anti-EGFR-antistoff, og effekten ved kolorektal kreft er dokumentert. Mekanistisk er koblingen til legemiddelindusert osteoporose usikker.

EGFR-signalering kan ha en rolle i osteoblastdifferensiering og benombygging, men effektretningen er uklar. EGFR-hemming kan tvert imot svekke beindannelse i stedet for å beskytte mot tap av benmasse. Anti-EGFR-behandling er også forbundet med hypomagnesemi og hypokalsemi, som kan påvirke benhelsen negativt. Den mekanistiske koblingen er derfor spekulativ og muligens motstridende.

Den høye TxGNN-scoren (0.9913) er kun en beregnet prediksjon fra TxGNN-modellen (deep learning) og er ikke bekreftet av kliniske eller litteraturbaserte data.

### Alternativ prediksjon (rangert nr. 2)

Modellen foreslår også **alvorlig ikke-proliferativ diabetisk retinopati** (score 0,9905, evidensnivå L5, beslutning: Hold). EGFR-signalering kan bidra til karskade i netthinnen, betennelse og patologisk angiogenese. Panitumumab er imidlertid et stort IgG2-antistoff gitt systemisk med begrenset penetrasjon til øyet, og anti-EGFR-midler gir øyetoksisitet (f.eks. keratitt, overflateproblemer på øyet, trikomegali). Det foreligger ingen intravitreale eller prekliniske data.

<!-- review:begin no-lic-20261106-panitumumab-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Det foreligger ingen intravitreale eller prekliniske data. At produktet kun har trukket tilbake tillatelse, kan også svekke gjennomførbarheten.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-panitumumab-1 -->

---

## Dokumentasjon fra kliniske studier

Det er for tiden ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er for tiden ingen relevant litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000741 | Vectibix | panitumumab | Colorectal Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-panitumumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Vectibix (EMA-produktnummer EMEA/H/C/000741), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Vectibix er indisert til behandling av voksne pasienter med metastatisk kolorektalkreft (mCRC) med villtype RAS:
> • i førstelinjebehandling i kombinasjon med FOLFOX eller FOLFIRI.
> • i andrelinjebehandling i kombinasjon med FOLFIRI for pasienter som har fått førstelinjebehandling med fluoropyrimidin-basert kjemoterapi (ekskludert irinotekan).
> • som monoterapi når kjemoterapiregimer med fluoropyrimidin, oksaliplatin og irinotekan har sviktet.

Kilde: [Vectibix — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/vectibix-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000741; preparatomtale oppdatert 07/05/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-panitumumab-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet terapi (monoklonalt anti-EGFR-antistoff), ikke konvensjonelt cytotoksisk middel |
| Risiko for myelosuppresjon | Se pakningsvedlegget for advarsler og forholdsregler |
| Klassifisering av emetogenisitet | Se pakningsvedlegget for advarsler og forholdsregler |
| Overvåkingspunkter | Se pakningsvedlegget; relevante hensyn er elektrolytter (magnesium, kalsium) samt hud og øyne |
| Håndtering og beskyttelse | Se pakningsvedlegget for advarsler og forholdsregler |

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (27 registrerte interaksjoner; utvalg av de viktigste):

- **Alvorlig (Major):** bevacizumab, irinotekan (inkl. liposomal), amiodaron, arsentrioksid, dofetilid, dronedaron, droperidol, aminolevulinsyre, levacetylmetadol
- **Moderat:** protonpumpehemmere (omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol), metoksalen, aminolevulinsyre (topisk), disopyramid, idelalisib

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner) vises det til pakningsvedlegget.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Begge prediksjonene bygger kun på modellberegning (L5) uten kliniske studier eller publikasjoner. Den mekanistiske koblingen er spekulativ og for osteoporose muligens motstridende. Sikkerhetsdata fra pakningsvedlegget mangler.

<!-- review:begin no-lic-20261106-panitumumab-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Produktet har dessuten kun en trukket tilbake tillatelse, og sikkerhetsdata fra pakningsvedlegget mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-panitumumab-2 -->

**For å gå videre kreves følgende:**
- Pakningsvedlegg med advarsler og kontraindikasjoner (blokkerende datamangel, må løses før sikkerhetsscreening)
- Data om virkningsmekanisme (MOA) fra DrugBank for å vurdere den mekanistiske koblingen
- Prekliniske eller mekanistiske studier på EGFR-hemming og benombygging (osteoporose) og på netthinnekar (retinopati)
- Avklaring av markedsstatus og tilgjengelighet i Norge
- Vurdering av administrasjonsvei og passform (spesielt ved okulær bruk) samt sikkerhetsprofil ved hypomagnesemi, hypokalsemi og øyetoksisitet

<!-- review:begin no-lic-20261106-panitumumab-3 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus og tilgjengelighet i Norge, siden tillatelsen er trukket tilbake» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-panitumumab-3 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «At produktet kun har trukket tilbake tillatelse, kan også svekke gjennomførbarheten» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «Produktet har dessuten kun en trukket tilbake tillatelse, og s» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden tillatelsen er trukket tilbake» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-12 | Tabell: Vectibix (EMEA/H/C/000741) er godkjent, ikke trukket tilbake | Erstattet av den programgenererte lisenstabellen (tidligere: Rettet) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Vectibix lagt inn som sitat | Avsnitt med kilder lagt til | [Vectibix — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/vectibix-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

