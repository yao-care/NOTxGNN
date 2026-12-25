---
layout: default
title: Fosaprepitant
parent: Kun modellprediksjon (L5)
nav_order: 180
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Fosaprepitant: predikert ny indikasjon Nefrogent syndrom med uhensiktsmessig antidiurese (evidensnivå L5). Opprinnelig indikasjon: Oppkast"
monitor_inn: "FOSAPREPITANT"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "pneumocystosis", "leprosy", "Cryptococcal meningitis", "multiple endocrine neoplasia", "intracranial abscess", "retinitis", "Plasmodium falciparum malaria", "echinococcus granulosus infectious disease", "hyperargininemia"]
---

# Fosaprepitant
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

## Fosaprepitant: Fra kvalme og oppkast ved kreft til nefrogent syndrom med uhensiktsmessig antidiurese
{: .text-alpha }

## Oppsummering i én setning

Fosaprepitant er en forløper (prodrug) til aprepitant og var opprinnelig godkjent mot oppkast og kvalme i forbindelse med kreftbehandling. TxGNN-modellen predikerer at legemidlet kan ha effekt ved **nefrogent syndrom med uhensiktsmessig antidiurese (NSIAD)**, men dette er en ren modellprediksjon: det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Oppkast; kreft (kvalme og oppkast ved kreftbehandling) |
| Predikert ny indikasjon | Nefrogent syndrom med uhensiktsmessig antidiurese |
| TxGNN-prediksjonsscore | 0,9992 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

<!-- review:begin no-lic-20261124b-fosaprepitant-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Antall tillatelser / 1 (0 gyldige, 1 kansellert)» Fjernet: raden gjentok antallet godkjenninger med status «kansellert», noe som ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); antall og status står i raden «Antall godkjenninger» og i lisenstabellen. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-fosaprepitant-1 -->

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Fosaprepitant (uoffisiell oversettelse): «Fosaprepitant er et prodrug av aprepitant, og de antiemetiske effektene kan følgelig tilskrives aprepitant. Aprepitant er en selektiv høyaffinitetsantagonist av humane substans P/nevrokinin 1 (NK-1)-reseptorer. Aprepitant har liten eller ingen affinitet for serotonin- (5-HT 3 ), dopamin- og kortikosteroidreseptorer, som er målene for eksisterende behandlinger av kjemoterapiindusert kvalme og oppkast (CINV).» Engelsk originaltekst: "Fosaprepitant is a prodrug of aprepitant and accordingly, its antiemetic effects are attributable to aprepitant. Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK-1) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors, the targets of existing therapies for chemotherapy-induced nausea and vomiting (CINV)." ([DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169), versjon av 2026-07-29; hentet 2026-11-19). Basert på kjent informasjon er fosaprepitant en forløper til aprepitant, en antagonist mot NK1-reseptoren (substans P-reseptoren). Effekten ved kjemoterapiindusert kvalme og oppkast er godt etablert.

NSIAD skyldes derimot aktiverende (gain-of-function) mutasjoner i vasopressin V2-reseptoren (AVPR2). Dette er en annen reseptorvei enn NK1-antagonisme, og det er ikke påvist noen mekanistisk kobling mellom de to. Den høye scoren er en grafbasert prediksjon uten støtte i kliniske data eller litteratur, og må tolkes med stor forsiktighet.

Blant de ti høyest rangerte prediksjonene (blant annet pneumocystose, lepra, kryptokokkmeningitt, malaria, ekinokokkose og hyperargininemi) mangler de fleste både mekanistisk begrunnelse og studier. Det eneste unntaket er **retinitt** (rangert som nr. 7, score 0,9968), der det finnes én prekliniske studie som gir en plausibel, men indirekte mekanisme (se under).

---

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert for den predikerte indikasjonen.

---

## Litteraturevidens

Det er for øyeblikket ingen relevant litteratur tilgjengelig for den predikerte indikasjonen (NSIAD).

For sammenligning er det for den alternative prediksjonen retinitt identifisert én preklinisk publikasjon:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [32058829](https://pubmed.ncbi.nlm.nih.gov/32058829/) | 2021 | Preklinisk (mus) | Ocular Immunology and Inflammation | Fosaprepitant blokkerte UVR-B-indusert NK1-reseptoruttrykk i øyevev, både i det eksponerte og det ueksponerte øyet |

Dette er indirekte, prekliniske data om øyeinflammasjon/-skade, ikke kliniske data hos pasienter med retinitt.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000743 | Ivemend | fosaprepitant | Vomiting; Cancer | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

Produsent: Merck Sharp & Dohme B.V.

<!-- review:begin no-lic-20261201s-fosaprepitant-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «B.V. Legemidlet er markedsført i Norge, og 1 av 1 markedsføringstillatelser er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-fosaprepitant-1 -->

---

<!-- review:begin no-lsmpc-20261225-fosaprepitant-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ivemend (EMA-produktnummer EMEA/H/C/000743), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Forebygging av kvalme og oppkast i forbindelse med sterkt- og moderat emetogen cancer-kjemoterapi hos voksne og pediatriske pasienter fra 6 måneders alder.
> IVEMEND 150 mg gis som en del av en kombinasjonsbehandling (se pkt. 4.2).

Kilde: [Ivemend — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ivemend-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000743; preparatomtale oppdatert 01/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-fosaprepitant-1 -->

## Cytotoksisitet

Fosaprepitant er et antiemetikum (NK1-antagonist) og ikke et cytostatikum. Legemidlet brukes imidlertid i støttebehandling ved kreftbehandling. Cytotoksisitetsvurdering er derfor ikke relevant, og seksjonen utelates.

---

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (ikke fra preparatomtale):** Leversvikt er registrert som kontraindikasjon i TxGNN-kunnskapsgrafen (PrimeKG).
- **Legemiddelinteraksjoner:** Totalt 100 interaksjoner er identifisert. Blant de første 20 som er oppført:
  - **Alvorlige (Major):** eliglustat, naloksegol
  - **Moderate:** blant andre deksametason, hydrokortison, betametason, budesonid, triamcinolon (kortikosteroider), klaritromycin, cimetidin, rabeprazol, lansoprazol, mikonazol, pioglitazon, saksagliptin, glimepirid, nateglinid, alosetron, dronabinol og naldemedin

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for nefrogent syndrom med uhensiktsmessig antidiurese har evidensnivå L5: den bygger kun på modellscore, uten kliniske studier, litteratur eller en plausibel mekanisme.

<!-- review:begin no-lic-20261201s-fosaprepitant-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «plausibel mekanisme. Legemidlet er markedsført i Norge, og 1 av 1 markedsføringstillatelser er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-fosaprepitant-2 -->

**For å gå videre kreves følgende:**
- Hentet og analysert preparatomtale (advarsler og kontraindikasjoner) fra legemiddelmyndighetene
- Fullstendige mekanismedata (MOA) fra DrugBank
- Mekanistisk og preklinisk validering av sammenhengen mellom NK1-antagonisme og AVPR2-drevet NSIAD
- Vurdering av om retinitt (preklinisk støtte, evidensnivå L4) bør prioriteres som en mer lovende forskningsretning
- Avklaring av administrasjonsvei og formuleringskompatibilitet for en eventuell ny indikasjon

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169) |
| 2026-11-24 | Fjernet: «&#124; Antall tillatelser &#124; 1 (0 gyldige, 1 kansellert) &#124;» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, 1 av 1 gyldig» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført, 1 av 1 gyldig» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ivemend lagt inn som sitat | Avsnitt med kilder lagt til | [Ivemend — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ivemend-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

