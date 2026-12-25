---
layout: default
title: Panobinostat
parent: Høy evidens (L1-L2)
nav_order: 310
evidence_level: L2
indication_count: 1
last_modified_at: 2026-12-25
description: "Panobinostat: predikert ny indikasjon Myeloid leukemi (evidensnivå L2). Opprinnelig indikasjon: Multippelt myelom"
monitor_inn: "panobinostat"
predicted_indications: ["myeloid leukemia"]
---

# Panobinostat
{: .fs-9 }

Evidensnivå: **L2** | Predikerte indikasjoner: **1** stk.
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

## Panobinostat: Fra multippelt myelom til myeloid leukemi
{: .text-alpha }

## Oppsummering i én setning

Panobinostat er en HDAC-hemmer (histondeacetylase-hemmer) som opprinnelig ble godkjent for behandling av multippelt myelom.
TxGNN-modellen predikerer at legemidlet kan være effektivt mot **myeloid leukemi**,
og i dag finnes det **16 kliniske studier** og **20 publikasjoner** i datagrunnlaget for denne retningen. Beviskvaliteten er likevel begrenset: den eneste fase 3-studien ble avsluttet tidlig med bare 52 pasienter.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Multippelt myelom |
| Predikert ny indikasjon | Myeloid leukemi |
| TxGNN-prediksjonsscore | 0,9970 |
| Evidensnivå | L2 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall markedsføringstillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Panobinostat (uoffisiell oversettelse): «Histondeacetylasehemmer». Engelsk originaltekst: "Histone deacetylase inhibitor" ([ChEMBL CHEMBL3545368 (panobinostat lactate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545368), CC BY-SA 3.0; hentet 2026-12-01). Basert på kjent kunnskap er panobinostat en pan-HDAC-hemmer. Effekten ved multippelt myelom er dokumentert, og mekanistisk kan den være anvendbar ved myeloid leukemi.

Ved myeloid leukemi (særlig akutt myeloid leukemi, AML) bidrar avvikende epigenetisk regulering og HDAC-aktivitet til at gener stenges av og at modning av celler blokkeres. HDAC-hemming kan gjenopprette uttrykk av nedregulerte tumorsuppressorgener, indusere differensiering og apoptose, og potensielt gjøre cellene mer følsomme for hypometylerende midler (f.eks. azacitidin) og cytostatika.

Prekliniske studier støtter dette: Det er rapportert IFNAR-avhengig differensiering via aktivering av plasmacytoide dendrittiske celler, samt aktivitet i bortezomib-resistente AML-modeller. Den høye TxGNN-scoren er konsistent med dette, men er kun en beregningsmessig prediksjon.

---

## Evidens fra kliniske studier

Tabellen viser de 10 mest relevante studiene (rangert etter vurdert relevans og størrelse).

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04326764](https://clinicaltrials.gov/study/NCT04326764) | Fase 3 | Avsluttet tidlig | 52 | Vedlikeholdsbehandling med panobinostat + donorlymfocyttinfusjon vs. DLI alene etter allogen stamcelletransplantasjon ved høyrisiko AML/MDS. Trolig underpowret |
| [NCT00946647](https://clinicaltrials.gov/study/NCT00946647) | Fase 1b/2 | Fullført | 113 | Panobinostat + azacitidin vs. azacitidin alene ved MDS, CMML og AML |
| [NCT01451268](https://clinicaltrials.gov/study/NCT01451268) | Fase 1/2 | Ukjent | 62 | Vedlikehold etter allogen transplantasjon ved høyrisiko MDS/AML (PANOBEST) |
| [NCT00880269](https://clinicaltrials.gov/study/NCT00880269) | Fase 2 | Fullført | 59 | Peroral panobinostat som monoterapi ved refraktær AML |
| [NCT01055483](https://clinicaltrials.gov/study/NCT01055483) | Fase 1b | Fullført | 59 | Dosefinning med Ara-C og mitoksantron som redningsbehandling ved residiverende/refraktær AML |
| [NCT00691938](https://clinicaltrials.gov/study/NCT00691938) | Fase 1/2 | Fullført | 52 | Panobinostat + decitabin hos pasienter ≥ 60 år med høyrisiko MDS/AML |
| [NCT01242774](https://clinicaltrials.gov/study/NCT01242774) | Fase 1b | Fullført | 46 | Dosefinning med idarubicin og cytarabin ved induksjon og konsolidering hos AML-pasienter ≤ 65 år |
| [NCT00840346](https://clinicaltrials.gov/study/NCT00840346) | Fase 1/2 | Fullført | 46 | Panobinostat + idarubicin og cytarabin hos nydiagnostiserte AML-pasienter ≥ 65 år |
| [NCT01463046](https://clinicaltrials.gov/study/NCT01463046) | Fase 1 | Fullført | 29 | Sikkerhet og dosering sammen med standard cytarabin og daunorubicin hos eldre med AML eller avansert MDS |
| [NCT02676323](https://clinicaltrials.gov/study/NCT02676323) | Fase 1 | Avsluttet tidlig | 19 | Panobinostat + fludarabin og cytarabin hos barn med residiverende/refraktær AML eller MDS |

Ytterligere studier i datagrunnlaget omfatter bl.a. pediatrisk fase 1 (NCT01321346), japansk fase 1b (NCT01613976) og studier ved kronisk myeloid leukemi (NCT00686218, NCT00449761, NCT00451035), men disse har liten utvalgsstørrelse eller begrenset relevans.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [24413064](https://pubmed.ncbi.nlm.nih.gov/24413064/) | 2014 | Fase Ib/II-studie | Blood Cancer Journal | Dobbel epigenetisk målretting med panobinostat og azacitidin hos 39 pasienter med AML/høyrisiko MDS som ikke hadde fått intensiv kjemoterapi |
| [32809242](https://pubmed.ncbi.nlm.nih.gov/32809242/) | 2020 | Klinisk studie | Cancer | Sikkerhet, farmakokinetikk og farmakodynamikk hos barn, ungdom og unge voksne med residiverende AML |
| [27485472](https://pubmed.ncbi.nlm.nih.gov/27485472/) | 2016 | Oversikt | Expert Opin Investig Drugs | Panobinostat ved AML, med vekt på epigenetisk dysregulering og udekket behov hos eldre/ikke-egnede pasienter |
| [23826641](https://pubmed.ncbi.nlm.nih.gov/23826641/) | 2013 | Oversikt | Expert Opin Investig Drugs | Panobinostat ved lymfoide og myeloide maligniteter |
| [31739588](https://pubmed.ncbi.nlm.nih.gov/31739588/) | 2019 | Oversikt | Cancers | HDAC-hemmere ved AML og begrunnelsen for epigenetisk behandling |
| [38965693](https://pubmed.ncbi.nlm.nih.gov/38965693/) | 2024 | Retningslinje | Pediatr Blood Cancer | Retningslinje for residiverende/refraktær myeloid leukemi hos barn med Downs syndrom; nevner azacitidin ± panobinostat som behandlingsalternativ |
| [35311997](https://pubmed.ncbi.nlm.nih.gov/35311997/) | 2022 | Preklinisk (mekanistisk) | Cancer Discovery | Terapeutisk differensiering av AML med panobinostat krever IFNAR-avhengig aktivering av plasmacytoide dendrittiske celler |
| [25612941](https://pubmed.ncbi.nlm.nih.gov/25612941/) | 2015 | Preklinisk | Leukemia Research | Panobinostat og marizomib i AML- og bortezomib-resistente modeller |
| [27725868](https://pubmed.ncbi.nlm.nih.gov/27725868/) | 2016 | Preklinisk (ex vivo) | Am J Transl Res | Synergi mellom ABT-199 (venetoklaks) og panobinostat ved AML |
| [26529495](https://pubmed.ncbi.nlm.nih.gov/26529495/) | 2015 | Preklinisk (ex vivo) | Cancer Biol Ther | Synergi mellom panobinostat og MK-1775 ved AML |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003725 | Farydak | panobinostat lactate anhydrous | Multiple Myeloma | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-panobinostat-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Farydak (EMA-produktnummer EMEA/H/C/003725), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Farydak er, i kombinasjon med bortezomib og deksametason, indisert til behandling av voksne pasienter med residiverende og/eller refraktær myelomatose som har fått minst to tidligere behandlingsregimer inkludert bortezomib og et immunmodulerende legemiddel.

Kilde: [Farydak — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/farydak-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003725; preparatomtale oppdatert 01/10/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-panobinostat-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Målrettet epigenetisk behandling (pan-HDAC-hemmer) som brukes som antineoplastisk middel |
| Risiko for myelosuppresjon | Se pakningsvedlegg/preparatomtale (trombocytopeni og nøytropeni er kjent for stoffklassen, men er ikke dokumentert i datagrunnlaget) |
| Emetogenisk klassifisering | Se pakningsvedlegg/preparatomtale |
| Overvåkingspunkter | Blodstatus med differensialtelling, lever- og nyrefunksjon, elektrolytter, EKG (QT-forlengelse er relevant gitt flere alvorlige interaksjoner) |
| Håndteringsbeskyttelse | Følg gjeldende forskrifter for håndtering av cytostatika |

---

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner** (527 interaksjoner registrert; utvalg nedenfor):

- **Alvorlige (Major):** acetylsalisylsyre, klaritromycin, levofloksacin, dolasetron, palonosetron, eliglustat, pikosulfat, polyetylenglykol (3350 med elektrolytter), natriumsulfat
- **Moderate:** famotidin, cimetidin, loperamid, aprepitant, deksametason, bisakodyl, naltrekson, metoklopramid, metreleptin, mikonazol
- **Milde (Minor):** metronidazol

Merk at flere av de alvorlige interaksjonene gjelder legemidler som påvirker QT-intervallet eller CYP-metabolisme, og dette bør vurderes nøye ved samtidig bruk.

Ellers henvises det til preparatomtalen for informasjon om advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Den høye TxGNN-scoren og flere fase 1/2-studier (blant annet med azacitidin) gir et rimelig biologisk grunnlag. Den eneste fase 3-studien ble avsluttet tidlig med bare 52 pasienter og kan ikke regnes som bekreftende evidens.

<!-- review:begin no-lic-20261106-panobinostat-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Den eneste fase 3-studien ble avsluttet tidlig med bare 52 pasienter og kan ikke regnes som bekreftende evidens. Produktet er avregistrert i Norge, og data om advarsler og kontraindikasjoner mangler, noe som hindrer sikkerhetsscreening.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-panobinostat-1 -->

**For å gå videre kreves følgende:**
- Innhente og analysere preparatomtale (advarsler og kontraindikasjoner), siden dette er en blokkerende datamangel
- Hente inn data om virkningsmekanisme (MOA) fra DrugBank
- Avklare hvorfor NCT04326764 ble avsluttet, og hente publiserte resultater fra fase 2-studiene (særlig NCT00946647 og NCT00880269)
- Vurdere tilgjengelighet i Norge, og avklare mulige administrasjonsveier
- Utarbeide en plan for sikkerhetsovervåking (blodstatus, QT/EKG) og håndtering av legemiddelinteraksjoner

<!-- review:begin no-lic-20261106-panobinostat-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Vurdere tilgjengelighet i Norge, siden Farydak er avregistrert, og avklare mulige administrasjonsveier» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-panobinostat-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Produktet er avregistrert i Norge, og data om advarsler og kontraindikasjoner mangler, noe som hindrer sikkerhetsscreening» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden Farydak er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [ChEMBL CHEMBL3545368 (panobinostat lactate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545368) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Farydak lagt inn som sitat | Avsnitt med kilder lagt til | [Farydak — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/farydak-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

