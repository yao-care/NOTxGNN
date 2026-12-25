---
layout: default
title: Imiquimod
parent: Kun modellprediksjon (L5)
nav_order: 212
evidence_level: L5
indication_count: 10
monitor_inn: "IMIQUIMOD"
predicted_indications: ["pre-malignant neoplasm", "benign neoplasm of buccal mucosa", "cervical neuroblastoma", "odontogenic cyst", "benign neoplasm of tongue", "nasopharyngeal teratoma", "cystic neoplasm", "inner ear neoplasm", "neoplasm of major salivary gland", "schwannoma of jugular foramen"]
last_modified_at: 2026-12-25
description: "Imiquimod: predikert ny indikasjon Premaligne neoplasmer (pre-malignant neoplasm) (evidensnivå L5). Opprinnelig indikasjon: Keratosis"
---

# Imiquimod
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

## Imiquimod: TLR7-agonist og immunmodulator → Premaligne neoplasmer (pre-malignant neoplasm)
{: .text-alpha }

## Oppsummering i én setning

Imiquimod er en topisk immunmodulator som brukes på huden. TxGNN-modellen spår at legemidlet kan være effektivt ved **premaligne neoplasmer (pre-malignant neoplasm)**. Dette støttes foreløpig av **2 kliniske studier** og **9 publikasjoner**, men studiene er små og gir ikke robust bevis for effekt.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Keratosis;Keratosis, Actinic; Condylomata Acuminata;Keratosis;Keratosis, Actinic;Carcinoma, Basal Cell |
| Predikert ny indikasjon | Premaligne neoplasmer (pre-malignant neoplasm) |
| TxGNN-prediksjonsscore | 0,9992 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Proceed with Guardrails |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Imiquimod (uoffisiell oversettelse): «Toll-lignende reseptor 7-agonist». Engelsk originaltekst: "Toll-like receptor 7 agonist" ([ChEMBL CHEMBL1282 (imiquimod): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1282), CC BY-SA 3.0; hentet 2026-12-01). Ut fra kjent farmakologi er imiquimod en agonist av Toll-like reseptor 7 (TLR7). Den utløser lokale medfødte og adaptive immunresponser (blant annet IFN-alfa, TNF-alfa og IL-12), som kan fjerne dysplastisk epitel.

Premaligne lesjoner som aktinisk keratose, og intraepiteliale neoplasier i anal-, vulva- og cervixområdet, deler et felles trekk: de er epiteliale forstadier til kreft, ofte knyttet til HPV. En immunstimulerende lokalbehandling er derfor mekanistisk plausibel. Gjennomgangsartikler omtaler imiquimod for forstadier til hudkreft og for intraepiteliale neoplasier.

Begrepet «premalign neoplasme» er imidlertid bredt, og effekten varierer med lokalisasjon og lesjonstype.

---

## Kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT00175643](https://clinicaltrials.gov/study/NCT00175643) | Fase 3 | Fullført | 20 | Åpen studie av imiquimod 5 % krem, 3 dager per uke i 1–2 sykluser, mot aktinisk keratose i hodet. Liten og ukontrollert. |
| [NCT02329171](https://clinicaltrials.gov/study/NCT02329171) | Fase 3 | Avsluttet | 9 | Randomisert studie av topisk imiquimod ved høygradig cervikal intraepitelial neoplasi (CIN 2–3). Avsluttet tidlig med bare 9 deltakere, og kan ikke si noe om effekt. |

---

## Litteraturbevis

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [23235673](https://pubmed.ncbi.nlm.nih.gov/23235673/) | 2012 | Systematisk oversikt (Cochrane) | Cochrane Database Syst Rev | Intervensjoner ved analkanalens intraepiteliale neoplasi, en premalign tilstand knyttet til HPV |
| [21491403](https://pubmed.ncbi.nlm.nih.gov/21491403/) | 2011 | Systematisk oversikt (Cochrane) | Cochrane Database Syst Rev | Medisinske intervensjoner ved høygradig vulvær intraepitelial neoplasi |
| [26516853](https://pubmed.ncbi.nlm.nih.gov/26516853/) | 2015 | Oversikt | Int J Mol Sci | Kombinasjonsbehandling med fotodynamisk terapi ved ikke-melanom hudkreft |
| [15584683](https://pubmed.ncbi.nlm.nih.gov/15584683/) | 2004 | Oversikt | Semin Cutan Med Surg | Topiske strategier (inkl. imiquimod) ved ikke-melanom hudkreft og forstadier |
| [20505896](https://pubmed.ncbi.nlm.nih.gov/20505896/) | 2010 | Oversikt | Skin Therapy Lett | Dagens behandling av aktinisk keratose, en premalign hudlesjon |
| [30284955](https://pubmed.ncbi.nlm.nih.gov/30284955/) | 2019 | Kasuistikk | Int J STD AIDS | Vellykket behandling av høygradig vulvær intraepitelial neoplasi med imiquimod 5 % hos nyretransplantert pasient |
| [15601490](https://pubmed.ncbi.nlm.nih.gov/15601490/) | 2004 | Kasuistikk | Int J STD AIDS | Bowenoid papulose på penis behandlet med imiquimod 5 % krem |
| [29500135](https://pubmed.ncbi.nlm.nih.gov/29500135/) | 2018 | Prekliniske studie | Urol Oncol | Farmakokinetikk og farmakodynamikk for TLR7-agonister i rotte |

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000179 | Aldara | imiquimod | Condylomata Acuminata; Keratosis; Keratosis, Actinic; Carcinoma, Basal Cell | Gyldig |
| EMEA/H/C/002387 | Zyclara | imiquimod | Keratosis; Keratosis, Actinic | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-imiquimod-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Aldara (EMA-produktnummer EMEA/H/C/000179), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Imiquimodkrem er indisert til lokalbehandling av:
> Utvortes genitale og perianale veneriske vorter (condylomata acuminata) hos voksne

Kilde: [Aldara — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/aldara-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000179; preparatomtale oppdatert 18/07/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-imiquimod-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner:** 59 mulige interaksjoner er registrert, men alvorlighetsgrad er ikke klassifisert. Eksempler: pantoprazol, morfin, omeprazol, prednison, simvastatin, warfarin, klopidogrel, hydroksyklorokin og ibuprofen.

Se preparatomtalen for øvrig sikkerhetsinformasjon, herunder advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails**

**Begrunnelse:**
Imiquimod har en plausibel immunologisk virkningsmekanisme og er allerede brukt ved aktinisk keratose, en premalign hudlesjon. De to fase 3-studiene er imidlertid små (n=20 og n=9) og gir ingen robust effektestimat. Støtten kommer hovedsakelig fra oversikter og kasuistikker.

**For å gå videre trengs følgende:**
- Data om virkningsmekanisme (MOA) fra legemiddeldatabasen
- Sikkerhetsdata fra preparatomtalen (advarsler og kontraindikasjoner)
- Større, kontrollerte studier for spesifikke typer premaligne lesjoner (for eksempel cervikal, vulvær og anal intraepitelial neoplasi)
- Tydelig avgrensning av hvilke lesjonstyper og lokalisasjoner som skal vurderes

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-12-01 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-12-01; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL1282 (imiquimod): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1282) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Aldara lagt inn som sitat | Avsnitt med kilder lagt til | [Aldara — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/aldara-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

