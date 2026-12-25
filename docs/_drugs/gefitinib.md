---
layout: default
title: Gefitinib
parent: Kun modellprediksjon (L5)
nav_order: 186
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Gefitinib: predikert ny indikasjon Gingival fibromatose (evidensnivå L5). Opprinnelig indikasjon: Ikke-småcellet lungekreft (Carcinoma, Non-Small-Cell Lung)"
monitor_inn: "GEFITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
---

# Gefitinib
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

## Gefitinib: Fra ikke-småcellet lungekreft til gingival fibromatose
{: .text-alpha }

## Oppsummering i én setning

Gefitinib er en EGFR-tyrosinkinasehemmer som opprinnelig brukes mot ikke-småcellet lungekreft.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **gingival fibromatose**, men for denne indikasjonen finnes det **ingen kliniske studier** og **ingen publikasjoner** som støtter prediksjonen. Den er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Ikke-småcellet lungekreft (Carcinoma, Non-Small-Cell Lung) |
| Predikert ny indikasjon | Gingival fibromatose |
| TxGNN-prediksjonsscore | 0.9989 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Gefitinib (uoffisiell oversettelse): «Epidermal vekstfaktorreseptor (EGFR) uttrykkes på celleoverflaten av både normale celler og kreftceller og spiller en rolle i prosessene for cellevekst og proliferasjon. Enkelte aktiverende EGFR-mutasjoner (delesjon i ekson 19 eller punktmutasjonen L858R i ekson 21) i NSCLC-celler er identifisert som bidragsytende til å fremme tumorcellevekst, blokkere apoptose, øke produksjonen av angiogene faktorer og legge til rette for metastaseprosessene. […] Gefitinib hemmer reversibelt kinaseaktiviteten til villtype-EGFR og visse aktiverende mutasjoner av EGFR, og forhindrer autofosforylering av tyrosinrester knyttet til reseptoren, og hemmer dermed videre nedstrøms signalering og blokkerer EGFR-avhengig proliferasjon.» Engelsk originaltekst: "The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation." ([DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41), versjon av 2023-02-28; hentet 2026-11-19). Gefitinib er kjent som en hemmer av EGFR-tyrosinkinase, og effekten ved EGFR-mutert ikke-småcellet lungekreft er godt dokumentert. Mekanistisk kunne en antiproliferativ effekt på fibroblaster tenkes, men dette er rent spekulativt.

Den høye TxGNN-scoren (0.9989) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Den er ikke støttet av noen kliniske studier eller litteratur for gingival fibromatose. Det finnes ingen direkte, datastøttet kobling mellom den opprinnelige indikasjonen (kreft) og den nye (en fibrøs overvekst i tannkjøttet). Prediksjonen bør derfor sees på som en hypotese og ikke som en terapeutisk begrunnelse.

---

## Kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert for denne indikasjonen.

---

## Litteraturevidens

Foreløpig finnes ingen relatert litteratur for denne indikasjonen.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001016 | Iressa | gefitinib | Carcinoma, Non-Small-Cell Lung | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-gefitinib-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og 1 av 1 registrerte godkjenninger er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-gefitinib-1 -->

---

<!-- review:begin no-lsmpc-20261225-gefitinib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Iressa (EMA-produktnummer EMEA/H/C/001016), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> IRESSA er indisert som monoterapi for behandling av voksne pasienter med lokalavansert eller metastatisk ikke-småcellet lungekreft (NSCLC) med aktiverende mutasjoner i EGFR-TK (se pkt. 4.4).

Kilde: [Iressa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/iressa-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001016; preparatomtale oppdatert 19/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-gefitinib-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Klassifisering | Målrettet terapi (EGFR-tyrosinkinasehemmer) |
| Risiko for myelosuppresjon | Se preparatomtalen for advarsler og forsiktighetsregler |
| Emetogenisitet | Se preparatomtalen for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Lever- og nyrefunksjon, lungesymptomer (se sikkerhetsavsnittet) |
| Håndtering og vern | Se preparatomtalen for advarsler og forsiktighetsregler |

---

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (PrimeKG, ikke preparattekst):** leversykdom, gallblæresykdom, interstitiell lungesykdom, lungefibrose og postinflammatorisk lungefibrose. Interstitiell lungesykdom er også beskrevet i litteraturen som en alvorlig bivirkning av gefitinib (inkludert et dødelig tilfelle av akutt pneumonitt).
- **Andre signaler i litteraturen:** hudtoksisitet (akneiform utslett, paronyki), QT-forlengelse og enkelte kardiovaskulære hendelser.
- **Legemiddelinteraksjoner:** 100 interaksjoner er funnet. De vanligste er av moderat alvorlighetsgrad:
  - Syrehemmende midler: famotidin, ranitidin, cimetidin, nizatidin, omeprazol, esomeprazol, pantoprazol, lansoprazol, deksolansoprazol, rabeprazol
  - Klaritromycin, aprepitant, deksametason, naltrekson
  - Soppmidler: mikonazol, klotrimazol
  - Troglitazon
  - I tillegg er kalsitriol og glimepirid registrert med ukjent alvorlighetsgrad.

Opplysninger om advarsler og kontraindikasjoner fra preparatomtalen mangler. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for gingival fibromatose bygger kun på modellscore (evidensnivå L5), uten kliniske studier eller litteratur. Sikkerhetsprofilen (blant annet interstitiell lungesykdom og hudtoksisitet) taler for forsiktighet.

<!-- review:begin no-lic-20261124b-gefitinib-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Den eneste norske godkjenningen er kansellert, og sikkerhetsprofilen (blant annet interstitiell lungesykdom og hudtoksisitet) taler for forsiktighet.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-gefitinib-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner fra legemiddelmyndighetenes kilder (blokkerende datamangel)
- Data om virkningsmekanisme (f.eks. fra DrugBank)
- Prekliniske data eller mekanistiske studier som viser at EGFR-hemming er relevant for gingival fibromatose
- Vurdering av administrasjonsvei og forholdet mellom nytte og risiko for en ikke-malign tilstand

---

**Merknad om andre prediksjoner:** De øvrige ni toppkandidatene (blant annet lungehilus-karsinom, godartet lungeneoplasme, lungegerminalcelletumor, pulmonal sulcus-neoplasme og junksjonell epidermolysis bullosa) har også anbefalingen Hold. De har enten ingen evidens eller bare indirekte evidens (evidensnivå L4–L5). Lungehilus-karsinom og pulmonal sulcus-neoplasme er anatomisk beslektet med den eksisterende lungekreftindikasjonen, men støttes bare av et enkelt kasuistisk tilfelle og indirekte litteratur.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-11-24 | Rettet: «Den eneste norske godkjenningen er kansellert, og sikkerhetsprofilen (blant annet interstitiell lungesykdom og hudtoksisitet) taler for forsiktighet.» → «Sikkerhetsprofilen (blant annet interstitiell lungesykdom og hudtoksisitet) taler for forsiktighet.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Iressa lagt inn som sitat | Avsnitt med kilder lagt til | [Iressa — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/iressa-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

