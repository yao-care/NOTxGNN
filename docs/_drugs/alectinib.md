---
layout: default
title: Alectinib
parent: Kun modellprediksjon (L5)
nav_order: 23
drugbank_id: DB11363
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Alectinib: predikert ny indikasjon Gingival fibromatose (evidensnivå L5). Opprinnelig indikasjon: Carcinoma, Non-Small-Cell Lung (ikke-småcellet lungekreft)"
monitor_inn: "Alectinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa"]
---

# Alectinib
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

## Alectinib: Fra ikke-småcellet lungekreft til gingival fibromatose (prediksjon uten reell støtte)
{: .text-alpha }

## Oppsummering i én setning

Alectinib er en ALK-hemmer som opprinnelig brukes mot **ikke-småcellet lungekreft (NSCLC)**.
TxGNN-modellen predikerer at legemidlet kan være effektivt mot **lung benign neoplasm (godartet lungeneoplasme)**, men de publikasjonene som er funnet gjelder i realiteten den allerede godkjente indikasjonen ALK-positiv NSCLC. **Ingen kliniske studier** og **ingen litteratur om godartede lungesvulster** støtter prediksjonen. Rangering etter TxGNN-score alene gir ingen reell reposisjoneringssignal.

> Merk: Rapporten tar utgangspunkt i prediksjonen med mest litteratur (rang 5, lung benign neoplasm). Prediksjon nr. 1 (gingival fibromatose) har høyest score, men ingen evidens.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Carcinoma, Non-Small-Cell Lung (ikke-småcellet lungekreft) |
| Predikert ny indikasjon | Lung benign neoplasm (godartet lungeneoplasme); høyest rangert er gingival fibromatose |
| TxGNN-prediksjonsscore | 0,9995 (godartet lungeneoplasme); 0,9997 (gingival fibromatose) |
| Evidensnivå | L5 formelt, men gjelder malign NSCLC og overføres ikke; reelt L5 for den predikerte indikasjonen |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (vent) |

<!-- review:begin no-lic-20261124b-alectinib-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Antall autorisasjoner / 1 (kansellert)» Fjernet: raden gjentok antallet godkjenninger med status «kansellert», noe som ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); antall og status står i raden «Antall godkjenninger» og i lisenstabellen. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-alectinib-1 -->

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Alectinib (uoffisiell oversettelse): «Alektinib er en tyrosinkinasehemmer som virker på ALK og RET. I ikke-kliniske studier hemmet alektinib ALK-fosforylering og ALK-mediert aktivering av de nedstrøms signalproteinene STAT3 og AKT, og reduserte tumorcellenes viabilitet i flere cellelinjer med ALK-fusjoner, -amplifikasjoner eller aktiverende mutasjoner.» Engelsk originaltekst: "Alectinib is a tyrosine kinase inhibitor that targets ALK and RET. In nonclinical studies, alectinib inhibited ALK phosphorylation and ALK-mediated activation of the downstream signaling proteins STAT3 and AKT, and decreased tumor cell viability in multiple cell lines harboring ALK fusions, amplifications, or activating mutations." ([DailyMed: Alecensa (alectinib hydrochloride) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c49deb-713b-427a-9670-08af08adcffb), versjon av 2026-08-21; hentet 2026-11-19). Ut fra kjent informasjon er alectinib en selektiv, ATP-konkurrerende hemmer av ALK (anaplastisk lymfomkinase), og farmakologidata viser også binding mot MET. Legemidlet har dokumentert effekt ved ALK-positiv NSCLC, inkludert CNS-aktivitet og effekt mot crizotinib-resistente celler.

Prediksjonen om godartet lungeneoplasme kommer fra TxGNN-modellen (deep learning), og scoren kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Sykdomsnavnet ligger nær lungeneoplasmer, som er den godkjente indikasjonen. Godartede lungesvulster har ingen kjent ALK-drevet biologi, og det finnes ingen plausibel begrunnelse for en kinasehemmer. Det samme gjelder de øvrige topprangerte prediksjonene (gingival fibromatose, lungefibrom, hamartom, junksjonell epidermolysis bullosa m.fl.): ingen identifisert mekanistisk kobling.

Den mest nærliggende, men fortsatt svake, indirekte evidensen gjelder lungegermcelletumor (rang 6): kasuistikker viser at ALK-omorganiserte nevroendokrine svulster har respondert på ALK-hemmere, men ingen gjelder kimcelletumorer.

---

## Klinisk studieevidens

For godartet lungeneoplasme: Foreløpig ingen relaterte kliniske studier registrert.

Til orientering finnes én studie for en annen prediksjon (lung germ cell tumor, rang 6):

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04644315](https://clinicaltrials.gov/study/NCT04644315) | Fase 2 | Avsluttet (terminated) | 1 | Enarmet, desentralisert studie av alectinib ved ALK-positive solide svulster utenom lungekreft. Kun 1 deltaker, gir ingen tolkbare effektdata. |

---

## Litteraturevidens

Litteraturen under er knyttet til prediksjonen «lung benign neoplasm», men gjelder malign ALK-positiv NSCLC (den godkjente indikasjonen), ikke godartede svulster.

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38598794](https://pubmed.ncbi.nlm.nih.gov/38598794/) | 2024 | RCT (fase 3, ALINA) | N Engl J Med | Adjuvant alectinib versus kjemoterapi ved reseksjonert ALK-positiv NSCLC |
| [28586279](https://pubmed.ncbi.nlm.nih.gov/28586279/) | 2017 | RCT (fase 3, ALEX) | N Engl J Med | Alectinib versus crizotinib ved ubehandlet avansert ALK-positiv NSCLC, inkl. CNS-sykdom |
| [28501140](https://pubmed.ncbi.nlm.nih.gov/28501140/) | 2017 | RCT (fase 3, J-ALEX) | Lancet | Alectinib versus crizotinib hos japanske pasienter med ALK-positiv NSCLC |
| [32418886](https://pubmed.ncbi.nlm.nih.gov/32418886/) | 2020 | RCT-oppdatering | Ann Oncol | Oppdatert totaloverlevelse og endelig PFS fra ALEX (opptil 5 år) |
| [41110693](https://pubmed.ncbi.nlm.nih.gov/41110693/) | 2026 | RCT (endelig analyse) | Ann Oncol | Endelig totaloverlevelsesanalyse av ALEX, med varighet av respons og langtidssikkerhet |
| [30902613](https://pubmed.ncbi.nlm.nih.gov/30902613/) | 2019 | RCT-oppdatering | J Thorac Oncol | Oppdatert effekt og sikkerhet, og betydning av EML4-ALK-variant i ALEX |
| [39368244](https://pubmed.ncbi.nlm.nih.gov/39368244/) | 2024 | Systematisk oversikt / nettverksmetaanalyse | Lung Cancer | Sammenligning av ALK-hemmere (inkl. lorlatinib) som førstelinjebehandling |
| [40222406](https://pubmed.ncbi.nlm.nih.gov/40222406/) | 2025 | Nettverksmetaanalyse | Value Health | Kostnadseffektivitet av alectinib, brigatinib og lorlatinib i førstelinje |
| [30069772](https://pubmed.ncbi.nlm.nih.gov/30069772/) | 2018 | Legemiddeloversikt | Recent Results Cancer Res | Alectinib som andregenerasjons ALK-hemmer med CNS-aktivitet |
| [31727555](https://pubmed.ncbi.nlm.nih.gov/31727555/) | 2019 | Oversikt | Rev Mal Respir | Behandlingsstrategier ved avansert ALK-positiv NSCLC |

---

## Markedsinformasjon for Norge/EØS

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004164 | Alecensa | alectinib hydrochloride | Carcinoma, Non-Small-Cell Lung | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-alectinib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Alecensa (EMA-produktnummer EMEA/H/C/004164), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Adjuvant behandling av resekterbar ikke-småcellet lungekreft (NSCLC)
> Alecensa som monoterapi er indisert som adjuvant behandling etter fullstendig tumorreseksjon hos voksne pasienter med ALK-positiv NSCLC med høy risiko for tilbakefall (se pkt. 5.1 for seleksjonskriterier).

Kilde: [Alecensa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/alecensa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004164; preparatomtale oppdatert 08/06/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-alectinib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Målrettet terapi (tyrosinkinasehemmer mot ALK/MET), ikke konvensjonell cytostatika |
| Myelosuppresjonsrisiko | Se pakningsvedlegget. Litteraturen beskriver anemi (vanligvis mild) og et tilfelle av hemolytisk anemi |
| Emetogenisitet | Se pakningsvedlegget |
| Overvåkingspunkter | Blodstatus, lever- og nyrefunksjon, triglyserider/lipider, vekt og hjerterytme (bradykardi/QTc) bør vurderes |
| Håndteringsbeskyttelse | Se pakningsvedlegget og lokale retningslinjer for håndtering av cytostatika |

---

## Sikkerhetsvurderinger

Offisielle data om advarsler og kontraindikasjoner fra pakningsvedlegget var ikke tilgjengelige i de innsamlede dataene. Se pakningsvedlegget for sikkerhetsinformasjon.

Bivirkninger beskrevet i litteraturen (kasuistikker og farmakovigilans):
- Hypertriglyseridemi-indusert pankreatitt
- Hemolytisk anemi
- Legemiddelreaksjon med eosinofili og systemiske symptomer (DRESS)
- Erythema multiforme
- Betydelig vektøkning (ca. 10 %)

Det er også relevant for kutane sykdommer som junksjonell epidermolysis bullosa at alectinib kan gi hudbivirkninger.

Legemiddelinteraksjoner: Ingen konkrete legemiddel–legemiddel-interaksjoner er oppgitt. Farmakologidata viser kun målene ALK og MET.

---

## Konklusjon og neste steg

**Beslutning: Hold (vent)**

**Begrunnelse:**
Alle prediksjonene er rent modellbaserte uten støtte fra kliniske studier eller litteratur for de predikerte sykdommene. L1-nivået for «lung benign neoplasm» gjelder malign ALK-positiv NSCLC og overføres ikke til godartede svulster.

<!-- review:begin no-lic-20261124b-alectinib-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg er den eneste autorisasjonen i Norge/EØS kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-alectinib-2 -->

**For å gå videre kreves følgende:**
- Pakningsvedlegg med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme (MOA)
- Biologisk rasjonale og prekliniske data som kobler ALK/MET-hemming til en av de predikerte sykdommene
- Vurdering av om en ALK-drevet undergruppe finnes (f.eks. ALK-positive nevroendokrine svulster), og eventuelt nye studier der

<!-- review:begin no-lic-20261124b-alectinib-3 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av årsaken til kansellert status i Norge/EØS» Fjernet: oppfølgingspunktet bygde på at godkjenningen(e) er kansellert, noe som ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-alectinib-3 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Alecensa (alectinib hydrochloride) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42c49deb-713b-427a-9670-08af08adcffb) |
| 2026-11-24 | Fjernet: «&#124; Antall autorisasjoner &#124; 1 (kansellert) &#124;» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Fjernet: «I tillegg er den eneste autorisasjonen i Norge/EØS kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Fjernet: «Avklaring av årsaken til kansellert status i Norge/EØS» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Alecensa lagt inn som sitat | Avsnitt med kilder lagt til | [Alecensa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/alecensa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

