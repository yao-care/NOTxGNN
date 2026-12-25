---
layout: default
title: Ruxolitinib
parent: Kun modellprediksjon (L5)
nav_order: 372
drugbank_id: DB08877
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "Ruxolitinib"
predicted_indications: ["uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lymphangiomyoma", "lymphangioleiomyomatosis", "liposarcoma", "familial rhabdoid tumor", "lung PEComa", "ovarian myxoid liposarcoma", "hemophagocytic syndrome associated with an infection", "acquired hemophagocytic lymphohistiocytosis associated with malignant disease"]
description: "Ruxolitinib: predikert ny indikasjon Uterine corpus perivascular epithelioid cell tumor (evidensnivå L5). Opprinnelig indikasjon: Vitiligo"
---

# Ruxolitinib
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

## Ruxolitinib: Uterine corpus perivascular epithelioid cell tumor
{: .text-alpha }

## Enkel oppsummering

Ruxolitinib er en JAK1/JAK2-hemmer som opprinnelig ble godkjent for vitiligo (krem, Opzelura) og for myeloproliferative sykdommer, polycytemia vera og graft-versus-host-sykdom (Jakavi).
TxGNN-modellen predikerer at legemidlet kan være virksomt ved **hemofagocytisk syndrom assosiert med infeksjon** (hemofagocytisk lymfohistiocytose, HLH).
Det finnes **ingen registrerte kliniske studier**, men **20 publikasjoner** støtter retningen. De er hovedsakelig case-serier, retrospektive studier og prekliniske studier.

Merknad: Rapporten fokuserer på den høyest rangerte indikasjonen med klinisk støtte i de innsamlede dataene. Den høyest rangerte prediksjonen i modellen er livmor-PEComa (rangert som nr. 1), men den har ingen underbyggende evidens (se «Andre prediksjoner»).

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Vitiligo; Myeloproliferative Disorders;Polycythemia Vera;Graft vs Host Disease |
| Predikert ny indikasjon | Uterine corpus perivascular epithelioid cell tumor |
| TxGNN-prediksjonsscore | 0.9973 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Proceed with Guardrails (fortsett med forbehold) |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Ruxolitinib (uoffisiell oversettelse): «Ruksolitinib, en kinasehemmer, hemmer Janus-assosierte kinaser (JAK), JAK1 og JAK2, som medierer signaleringen til en rekke cytokiner og vekstfaktorer som er viktige for hematopoese og immunfunksjon. JAK-signalering innebærer rekruttering av STAT (signaltransdusere og aktivatorer av transkripsjon) til cytokinreseptorer, aktivering og påfølgende lokalisering av STAT til cellekjernen, noe som fører til modulering av genuttrykk.» Engelsk originaltekst: "Ruxolitinib, a kinase inhibitor, inhibits Janus Associated Kinases (JAKs), JAK1 and JAK2, which mediate the signaling of a number of cytokines and growth factors that are important for hematopoiesis and immune function. JAK signaling involves recruitment of STATs (signal transducers and activators of transcription) to cytokine receptors, activation, and subsequent localization of STATs to the nucleus leading to modulation of gene expression." ([DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b), versjon av 2026-07-20; hentet 2026-11-19). Ut fra kjent informasjon hemmer ruxolitinib JAK1, JAK2, JAK3 og TYK2. Dette er kinaser som formidler signalering fra mange cytokiner.

HLH er en livstruende hyperinflammatorisk tilstand. Den kjennetegnes av overaktivering av T-celler og makrofager og av overproduksjon av proinflammatoriske cytokiner, særlig interferon-γ (IFN-γ). Ruxolitinib demper signalering nedstrøms for IFN-γ og andre cytokiner. Dette gir en plausibel mekanistisk kobling mellom legemidlet og sykdommen.

Koblingen støttes av prekliniske arbeider:
- En musemodell av HLH viser at ruxolitinib demper T-celleaktivering og betennelse (PMID 31015190).
- JAK/STAT-hemming sensibiliserer CD8 T-celler for deksametason-indusert apoptose ved hyperinflammasjon (PMID 32530039).

Den opprinnelige indikasjonen (graft-versus-host-sykdom, en immunmediert hyperinflammatorisk tilstand) har klare likhetstrekk med HLH når det gjelder cytokindrevet patologi.

---

## Evidens fra kliniske studier

Currently no related clinical trials registered. Dette gjelder både ClinicalTrials.gov og ICTRP i de innsamlede dataene. Merk likevel at den pediatriske studien PMID 35344583 er registrert i det kinesiske registeret ChiCTR (ChiCTR2000031702).

---

## Litteraturevidens

Utvalg av de mest relevante publikasjonene (prioritert etter studietype og direkte relevans for ruxolitinib):

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [35344583](https://pubmed.ncbi.nlm.nih.gov/35344583/) | 2022 | Prospektiv, responsbasert stratifisert behandlingsstudie (pediatrisk) | Blood | Ruxolitinib som førstelinjebehandling ved pediatrisk HLH, med stratifisering basert på tidlig respons |
| [33523540](https://pubmed.ncbi.nlm.nih.gov/33523540/) | 2021 | Case-serie | Eur J Haematol | Ruxolitinib som tilleggsbehandling ved sekundær HLH |
| [37787838](https://pubmed.ncbi.nlm.nih.gov/37787838/) | 2023 | Case-serie (compassionate use) | Ann Hematol | Sintilimab i kombinasjon med ruxolitinib hos 12 voksne med EBV-assosiert HLH |
| [31879790](https://pubmed.ncbi.nlm.nih.gov/31879790/) | 2020 | Kohort/case-serie | Ann Hematol | Ruxolitinib ved steroidrefraktær akutt GVHD hos 12 pasienter med EBV-HLH etter allo-HSCT |
| [40665481](https://pubmed.ncbi.nlm.nih.gov/40665481/) | 2025 | Retrospektiv | Br J Haematol | Ruxolitinib-basert regime (n = 53) sammenlignet med justert HLH-94-kjemoterapi (n = 42) ved pediatrisk EBV-HLH |
| [41934358](https://pubmed.ncbi.nlm.nih.gov/41934358/) | 2026 | Retrospektiv landsomfattende undersøkelse | Pediatr Hematol Oncol | Bruk av ruxolitinib hos 17 japanske barn med HLH (off-label) |
| [38691058](https://pubmed.ncbi.nlm.nih.gov/38691058/) | 2024 | Kasuistikk | J Pediatr Hematol Oncol | Emapalumab + ruxolitinib + deksametason ved EBV-HLH med multiorganskade og alvorlig infeksjon |
| [36263041](https://pubmed.ncbi.nlm.nih.gov/36263041/) | 2022 | Kasuistikk | Front Immunol | Ruxolitinib som førstelinjebehandling ved sekundær HLH hos pasienter med AIDS |
| [31015190](https://pubmed.ncbi.nlm.nih.gov/31015190/) | 2019 | Preklinisk (musemodell) | Blood | Virkningsmekanismer for ruxolitinib i murine HLH-modeller |
| [32530039](https://pubmed.ncbi.nlm.nih.gov/32530039/) | 2020 | Preklinisk/mekanistisk | Blood | JAK/STAT-hemming sensibiliserer CD8 T-celler for deksametason-indusert apoptose |

Det ble funnet 20 publikasjoner totalt. Studietypene er delvis utledet fra titler og sammendrag, og ingen av dem er randomiserte kontrollerte studier.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002464 | Jakavi | ruxolitinib phosphate | Myeloproliferative Disorders; Polycythemia Vera; Graft vs Host Disease | Gyldig |
| EMEA/H/C/005843 | Opzelura | ruxolitinib phosphate | Vitiligo | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-ruxolitinib-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Jakavi (EMA-produktnummer EMEA/H/C/002464), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Myelofibrose (MF)
> Jakavi er indisert til behandling av sykdomsrelatert splenomegali eller symptomer hos voksne pasienter med primær myelofibrose (også kjent som kronisk idiopatisk myelofibrose), post-polycytemia vera myelofibrose eller post-essensiell trombocytemi myelofibrose.

Kilde: [Jakavi — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/jakavi-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002464; preparatomtale oppdatert 10/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ruxolitinib-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner / farmakologiske mål**: Ruxolitinib virker på JAK1, JAK2, JAK3 og TYK2. Det ble ikke funnet spesifikke legemiddel-legemiddel-interaksjoner med angitt alvorlighetsgrad.

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner), se preparatomtalen.

---

## Andre prediksjoner

| Rangering | Sykdom | Score | Evidensnivå | Anbefaling |
|------|------|------|------|------|
| 1 | Livmor-PEComa (perivaskulær epiteloidcelletumor) | 0,9973 | L5 | Hold |
| 2 | Benign PEComa | 0,9973 | L5 | Hold |
| 3 | Lymfangiomyom | 0,9972 | L5 | Hold |
| 4 | Lymfangioleiomyomatose | 0,9964 | L5 | Hold |
| 5 | Liposarkom | 0,9952 | L5 | Forskningsspørsmål |
| 6 | Familiær rhabdoid tumor | 0,9949 | L5 | Hold |
| 7 | Lunge-PEComa | 0,9944 | L5 | Hold |
| 8 | Ovarielt myxoid liposarkom | 0,9939 | L5 | Hold |
| 10 | Ervervet HLH assosiert med malign sykdom | 0,9932 | L4 | Forskningsspørsmål |

PEComa-gruppen er hovedsakelig drevet av mTOR-aktivering, og det finnes ingen støtte for en JAK-STAT-kobling i dataene. For liposarkom finnes to prekliniske studier (2019, 2022) som kobler myxoid liposarkom til JAK-STAT-signalering, men uten kliniske data. For HLH assosiert med malign sykdom er evidensen indirekte og hentet fra generelle HLH-data.

---

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (fortsett med forbehold)**

**Begrunnelse:**
Det finnes en klar mekanistisk kobling (JAK1/2-hemming av IFN-γ-drevet hyperinflammasjon) og en rekke kliniske rapporter, blant dem en prospektiv pediatrisk studie, som støtter bruk ved HLH. Evidensen er likevel overveiende ikke-randomisert, og ingen registrerte kliniske studier er identifisert.

**For å gå videre trengs følgende:**
- Randomiserte, kontrollerte studier, eller i det minste prospektive studier med større utvalg
- Data om virkningsmekanisme (MOA) fra legemiddeldatabasen
- Innhenting og gjennomgang av preparatomtale (advarsler og kontraindikasjoner), som er en blokkerende datamangel for sikkerhetsscreening
- Avklaring av regulatorisk status i Norge
- Sikkerhetsovervåkingsplan, særlig for infeksjonsrisiko og cytopeni hos pasienter med HLH
- Avklaring av administrasjonsvei og formulering (Opzelura er en topisk krem, mens HLH krever systemisk behandling)

<!-- review:begin no-lic-20261124b-ruxolitinib-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av regulatorisk status i Norge, siden begge godkjenningene er kansellert» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-ruxolitinib-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b) |
| 2026-11-24 | Rettet: «Avklaring av regulatorisk status i Norge, siden begge godkjenningene er kansellert» → «Avklaring av regulatorisk status i Norge» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Jakavi lagt inn som sitat | Avsnitt med kilder lagt til | [Jakavi — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/jakavi-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

