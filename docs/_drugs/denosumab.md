---
layout: default
title: Denosumab
parent: Kun modellprediksjon (L5)
nav_order: 123
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Denosumab: predikert ny indikasjon Alvorlig ikke-proliferativ diabetisk retinopati (evidensnivå L5). Opprinnelig indikasjon: Tap av benmasse, postmenopausal osteoporose, osteoporose"
monitor_inn: "DENOSUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
---

# Denosumab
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

## Denosumab: Fra osteoporose og kjempecelletumor i bein til alvorlig ikke-proliferativ diabetisk retinopati
{: .text-alpha }

## Sammendrag i én setning

Denosumab er en RANKL-hemmer som opprinnelig brukes mot osteoporose (inkludert postmenopausal osteoporose), tap av benmasse og kjempecelletumor i bein.
TxGNN-modellen forutsier at legemidlet kan ha effekt mot **alvorlig ikke-proliferativ diabetisk retinopati**,
men det finnes **ingen kliniske studier** og **ingen litteratur som direkte undersøker retinopati** for denne indikasjonen. Prediksjonen er foreløpig kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Tap av benmasse, postmenopausal osteoporose, osteoporose |
| Predikert ny indikasjon | Alvorlig ikke-proliferativ diabetisk retinopati |
| TxGNN-prediksjonsscore | 0,9963 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: minst 20) |
| Antall godkjenninger | minst 20 |
| Anbefalt beslutning | Hold |

<!-- review:begin no-lic-20261201p-denosumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Antall tillatelser / 20 (alle opphevet)» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201p-denosumab-1 -->

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Denosumab (uoffisiell oversettelse): «Denosumabprodukter binder seg til RANKL, et transmembrant eller løselig protein som er essensielt for dannelse, funksjon og overlevelse av osteoklaster, cellene som er ansvarlige for benresorpsjon. Denosumabprodukter forhindrer at RANKL aktiverer sin reseptor, RANK, på overflaten av osteoklaster og deres forstadier.» Engelsk originaltekst: "Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors." ([DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd), versjon av 2026-11-04; hentet 2026-11-19). Basert på kjent informasjon er denosumab et monoklonalt antistoff som hemmer RANKL, og effekten ved osteoporose og kjempecelletumor i bein er etablert. Mekanistisk kan det tenkes at det er relevant for diabetisk retinopati.

RANKL/RANK-signalering har blitt foreslått å spille en rolle i betennelse og karbiologi, noe som i teorien kan knyttes til mikrovaskulær sykdom i netthinnen. Dette er spekulativt og ikke validert for retinopati. Likhet mellom opprinnelig og ny indikasjon er ikke vurdert, og mekanismen kunne ikke krysskontrolleres mot kuraterte legemiddeldata.

Det finnes også en nærliggende prediksjon for **diabetisk retinopati** generelt (score 0,9923). Heller ikke denne har kliniske studier, og de to funnede publikasjonene gir bare indirekte kontekst (se under).

---

## Kliniske studier

Foreløpig er ingen relevante kliniske studier registrert.

---

## Litteraturevidens

For alvorlig ikke-proliferativ diabetisk retinopati finnes ingen relevant litteratur i datagrunnlaget. For den bredere prediksjonen diabetisk retinopati ble to publikasjoner identifisert. Ingen av dem evaluerer retinopati som utfall:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | Observasjonsstudie/oversikt (antatt ut fra tittel) | Diabetes, Obesity & Metabolism | Denosumab ved osteoporose var knyttet til lavere forekomst av type 2-diabetes, lavere risiko for fotsår og lavere dødelighet sammenlignet med bisfosfonater. Analyse av reelle kohortdata med systematisk oversikt og metaanalyse. |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | Observasjonsstudie/kohort (antatt ut fra tittel) | Cureus | Vurdering av bruken av FRAX-verktøyet for risiko for brudd hos voksne med type 2-diabetes. Omhandler ikke denosumab mot retinopati. |

---

## Markedsinformasjon for Norge

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261201s-denosumab-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «20 gyldige tillatelser er markedsført.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-denosumab-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001120 | Prolia | denosumab | Bone Resorption; Osteoporosis, Postmenopausal; Osteoporosis | Gyldig |
| EMEA/H/C/002173 | Xgeva | denosumab | Giant Cell Tumor of Bone; Neoplasms, Bone Tissue | Gyldig |
| EMEA/H/C/006152 | Izamby | denosumab | Bone Resorption; Osteoporosis; Osteoporosis, Postmenopausal | Gyldig |
| EMEA/H/C/006156 | Stoboclo | denosumab | Osteoporosis, Postmenopausal; Osteoporosis; Bone Resorption | Gyldig |
| EMEA/H/C/006199 | Denbrayce | denosumab | Neoplasms, Bone Tissue; Giant Cell Tumor of Bone | Gyldig |
| EMEA/H/C/006238 | Ponlimsi | denosumab | Bone Resorption; Osteoporosis; Osteoporosis, Postmenopausal | Gyldig |
| EMEA/H/C/006239 | Degevma | denosumab | Giant Cell Tumor of Bone; Neoplasms, Bone Tissue | Gyldig |
| EMEA/H/C/006268 | Conexxence | denosumab | Osteoporosis; Osteoporosis, Postmenopausal; Bone Resorption | Gyldig |
| EMEA/H/C/006269 | Bomyntra | denosumab | Neoplasms, Bone Tissue; Giant Cell Tumor of Bone | Gyldig |
| EMEA/H/C/006378 | Wyost | denosumab | Giant Cell Tumor of Bone; Neoplasms, Bone Tissue | Gyldig |
| EMEA/H/C/006398 | Jubereq | denosumab | Neoplasms, Bone Tissue; Giant Cell Tumor of Bone | Gyldig |
| EMEA/H/C/006399 | Osvyrti | denosumab | Bone Resorption; Osteoporosis; Osteoporosis, Postmenopausal | Gyldig |
| EMEA/H/C/006436 | Junod | denosumab | Bone Resorption; Osteoporosis; Osteoporosis, Postmenopausal | Gyldig |
| EMEA/H/C/006437 | Yaxwer | denosumab | Neoplasms, Bone Tissue; Giant Cell Tumor of Bone | Gyldig |
| EMEA/H/C/006468 | Xbryk | denosumab | Neoplasms, Bone Tissue; Giant Cell Tumor of Bone | Gyldig |
| EMEA/H/C/006492 | Osqay | denosumab | Bone Resorption | Gyldig |
| EMEA/H/C/006507 | Rolcya | denosumab | Osteoporosis; Osteoporosis, Postmenopausal; Bone Resorption | Gyldig |
| EMEA/H/C/006526 | Evfraxy | denosumab | Bone Resorption; Osteoporosis; Osteoporosis, Postmenopausal | Gyldig |
| EMEA/H/C/006722 | Xbonzy | denosumab | Giant Cell Tumor of Bone; Neoplasms, Bone Tissue | Gyldig |
| EMEA/H/C/006797 | Denosumab Intas | denosumab | Bone Resorption; Osteoporosis; Osteoporosis, Postmenopausal | Gyldig |

Tabellen viser 20 av 32 sentrale EU-godkjenninger i disse dataene (gyldige først).

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-denosumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Bomyntra (EMA-produktnummer EMEA/H/C/006269), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Forebygging av skjelettrelaterte hendelser (patologisk fraktur, strålebehandling av ben, ryggmargskompresjon eller benkirurgi) hos voksne med fremskredne maligniteter som involverer skjelettet (se pkt. 5.1).

Kilde: [Bomyntra — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/bomyntra-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/006269; preparatomtale oppdatert 24/08/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-denosumab-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Totalt 100 interaksjoner er registrert. Alle viste nivå **moderat** blant de 20 som er listet. Hovedgrupper:
  - Kortikosteroider: hydrokortison, triamcinolon (inkl. oftalmisk), deksametason, betametason, budesonid, prednisolon, prednison, metylprednisolon, kortikotropin og tetrakosaktid
  - Radiofarmaka/immunmodulerende kreftmidler: ibritumomab tiuxetan, jobenguan (I-131), tositumomab (med og uten I-131), levamisol
  - Andre: trimetreksat, merkaptopurin, dupilumab, takrolimus

Se preparatomtalen for øvrig sikkerhetsinformasjon, inkludert advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun modellbasert (L5) uten kliniske studier eller direkte litteratur for retinopati. Sikkerhetsdata fra preparatomtale mangler.

<!-- review:begin no-lic-20261106-denosumab-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Alle norske tillatelser er dessuten opphevet, og sikkerhetsdata fra preparatomtale mangler.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-denosumab-1 -->

**For å gå videre kreves:**
- Preparatomtale med advarsler og kontraindikasjoner fra DMP
- Data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Prekliniske data eller mekanistiske studier på RANKL/RANK i netthinnens mikrokarsykdom
- Retrospektive kohortstudier med retinopati som utfall hos denosumab-behandlede pasienter med diabetes
- Avklaring av markedsstatus og tilgjengelige administrasjonsveier i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Alle norske tillatelser er dessuten opphevet, og s» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |
| 2026-12-01 | «20 gyldige tillatelser markedsført» → henvisning til hurtigoversikt og tabell | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Fjernet: «&#124; Antall tillatelser &#124; 20 (alle opphevet) &#124;» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Bomyntra lagt inn som sitat | Avsnitt med kilder lagt til | [Bomyntra — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/bomyntra-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

