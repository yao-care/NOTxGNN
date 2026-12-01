---
layout: default
title: Reteplase
parent: Kun modellprediksjon (L5)
nav_order: 357
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "RETEPLASE"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "heparin cofactor 2 deficiency", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "antithrombin deficiency type 2", "hemolytic anemia due to glucophosphate isomerase deficiency"]
description: "Reteplase: predikert ny indikasjon Congenital coronary artery anomaly (evidensnivå L5). Opprinnelig indikasjon: Myocardial Infarction"
---

# Reteplase
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **7** stk.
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

## Reteplase: Congenital coronary artery anomaly
{: .text-alpha }

## Oppsummering i én setning

Reteplase er et rekombinant vevsplasminogenaktivator-preparat (trombolytikum) som opprinnelig brukes til behandling av akutt myokardinfarkt.
TxGNN-modellen predikerer at det kan være effektivt ved **posteroinferiørt myokardinfarkt**, men dette er en undertype av den allerede godkjente indikasjonen, og det finnes **ingen kliniske studier** og **ingen publikasjoner** som spesifikt støtter denne prediksjonen.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Myocardial Infarction |
| Predikert ny indikasjon | Congenital coronary artery anomaly |
| TxGNN-prediksjonsscore | 0.9980 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Sentral EU-godkjenning (EMA) avregistrert (1 av 1) – nasjonale markedsføringstillatelser (DMP) finnes ikke i dataene som er brukt her |
| Antall godkjenninger | 1 (gyldige: 0) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Reteplase (uoffisiell oversettelse): «Eksogent protein av vevstype-plasminogenaktivator». Engelsk originaltekst: "Tissue-type plasminogen activator exogenous protein" ([ChEMBL CHEMBL2107885 (reteplase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107885), CC BY-SA 3.0; hentet 2026-11-19). Basert på kjent informasjon er reteplase en rekombinant vevsplasminogenaktivator som omdanner plasminogen til plasmin og dermed løser opp blodpropper i kransarteriene. Effekten ved akutt myokardinfarkt er etablert, og mekanismen kan i prinsippet også gjelde for anatomiske undertyper av infarkt.

Posteroinferiørt myokardinfarkt er en anatomisk undertype av den godkjente indikasjonen. Dette er derfor ikke en reell ompakking av legemidlet (repurposing), men faller inn under den opprinnelige indikasjonen.

For andre høyt rangerte prediksjoner er bildet svakere:
- **Posterolateralt og septalt myokardinfarkt:** Også undertyper av myokardinfarkt. Kun enkeltstående kasuistikker er koblet til disse, og de viser ikke effekt av reteplase for den aktuelle undertypen.
- **Koronarstenose (rang 5):** Eneste prediksjon med noe relevant litteratur (evidensnivå L4), men studiene er sekundæranalyser eller studier av «facilitert PCI» hos infarktpasienter, og evidensen er indirekte.

## Klinisk studieevidens

Foreløpig er det ingen registrerte kliniske studier knyttet til denne prediksjonen.

## Litteraturevidens

For posteroinferiørt myokardinfarkt finnes foreløpig ingen relatert litteratur. Under er litteratur knyttet til nærliggende prediksjoner som illustrerer evidensbildet:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [15800019](https://pubmed.ncbi.nlm.nih.gov/15800019/) | 2005 | Kohort | European Heart Journal | Prognostisk betydning av aPTT etter reteplase eller halv dose reteplase pluss abciksimab (GUSTO-V) |
| [11079647](https://pubmed.ncbi.nlm.nih.gov/11079647/) | 2000 | Klinisk studie | J Am Coll Cardiol | Tidlig PCI etter reteplase med eller uten abciksimab ved akutt myokardinfarkt (SPEED/GUSTO-4 pilot) |
| [21351226](https://pubmed.ncbi.nlm.nih.gov/21351226/) | 2011 | Kasuistikk | Catheter Cardiovasc Interv | Primær PCI av ubeskyttet venstre hovedstamme, tilrettelagt med intrakoronar reteplase, ved posterolateralt infarkt |
| [16786798](https://pubmed.ncbi.nlm.nih.gov/16786798/) | 2005 | Kasuistikk | Przeglad Lekarski | Akutt inferiørt og høyre ventrikkelinfarkt hos pasient med atrieseptumdefekt; reteplase og abciksimab ga elektrokardiografisk reperfusjon |
| [34512848](https://pubmed.ncbi.nlm.nih.gov/34512848/) | 2021 | Oversikt/kasuistikk | Pan African Medical Journal | De Winter-mønster i EKG ved spontan koronardisseksjon; vurderer ikke reteplase |

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000105 | Rapilysin | reteplase | Myocardial Infarction | Trukket tilbake |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner:** Totalt 100 interaksjoner er registrert. Eksempler på de viktigste (alvorlighetsgrad «Major», økt blødningsrisiko er forventet for antitrombotiske midler):
  - Abciksimab
  - Apiksaban
  - Betriksaban
  - Acalabrutinib
  - Avapritinib
  - Deferasirox
  - Ibritumomab tiuxetan og tositumomab (inkl. I-131)
- **Moderate interaksjoner** omfatter blant annet acetylsalisylsyre, ketorolak, ibuprofen, celekoksib, diklofenak (topikal), aminokapronsyre, omega-3-fettsyrer, fenfluramin, deksfenfluramin og sibutramin.

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner), se preparatomtalen.

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den predikerte indikasjonen er en undertype av den allerede godkjente indikasjonen, og det finnes verken kliniske studier eller direkte litteratur. Den høye scoren er trolig et resultat av ontologinærhet.Den sentrale EU-godkjenningen for Rapilysin (EMEA/H/C/000105) er dessuten trukket tilbake; nasjonale markedsføringstillatelser (DMP) finnes ikke i dataene som er brukt her.

<!-- review:begin no-lic-20261031-reteplase-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Produktet er dessuten ikke lenger markedsført i Norge.» Fjernet: opplysningen stemte ikke med EMAs godkjenningsdata (2026-10-31). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Oppdatert 2026-12-01: faste antall og statuser for godkjenningene er fjernet; oppdatert status står i hurtigoversikten og i lisenstabellen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261031-reteplase-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA) fra DrugBank
- Direkte kliniske data for den aktuelle undertypen, eller en avklaring av at den allerede dekkes av den opprinnelige indikasjonen
- Avklaring av kommersiell tilgjengelighet, siden godkjenningen for Rapilysin (EMEA/H/C/000105) er trukket tilbake
- Eventuelt fokus på koronarstenose (L4) som et mulig forskningsspørsmål, med forbehold om at facilitert PCI generelt ikke har vist klar nytte

<!-- review:begin no-lic-20261201s-reteplase-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Avklaring av kommersiell tilgjengelighet, siden den eneste godkjenningen er kansellert» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-reteplase-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | Fjernet: «P u t t kk nger N g» | Rettet (revidert 2026-12-01; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL2107885 (reteplase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107885) |
| 2026-12-01 | «den eneste godkjenningen er kansellert» → Rapilysin er trukket tilbake | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

