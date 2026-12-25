---
layout: default
title: Vestronidase Alfa
parent: Kun modellprediksjon (L5)
nav_order: 450
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Vestronidase Alfa: predikert ny indikasjon Scheie syndrom (evidensnivå L5). Opprinnelig indikasjon: Mukopolysakkaridose VII"
monitor_inn: "VESTRONIDASE ALFA"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "Sanfilippo syndrome", "camptodactyly, myopia, and fibrosis of the medial rectus muscle of eye", "ptosis-vocal cord paralysis syndrome", "ptosis-strabismus-ectopic pupils syndrome", "ptosis-upper ocular movement limitation-absence of lacrimal punctum syndrome", "congenital Horner syndrome (disease)"]
---

# Vestronidase Alfa
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **8** stk.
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

## Vestronidase alfa: Fra mukopolysakkaridose VII til Scheie syndrom
{: .text-alpha }

## Kort oppsummering

Vestronidase alfa er en rekombinant human beta-glukuronidase (enzymerstatningsbehandling) som opprinnelig brukes til å behandle mukopolysakkaridose VII (MPS VII, Sly syndrom).
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **Scheie syndrom** (høyeste prediksjon), men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne bruken. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Mukopolysakkaridose VII |
| Predikert ny indikasjon | Scheie syndrom |
| TxGNN-prediksjonsscore | 0.9990 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Vestronidase Alfa (uoffisiell oversettelse): «Mukopolysakkaridose VII (MPS VII eller Slys syndrom) er en lysosomal sykdom som kjennetegnes av mangel på GUS, noe som fører til opphopning av GAG i celler i hele kroppen og dermed vevs- og organskade i flere organsystemer. Vestronidase alfa-vjbk er en rekombinant form av humant GUS og er ment å tilføre eksogent GUS-enzym for opptak i cellulære lysosomer.» Engelsk originaltekst: "Mucopolysaccharidosis VII (MPS VII or Sly syndrome) is a lysosomal disorder characterized by the deficiency of GUS that results in GAG accumulation in cells throughout the body leading to multisystem tissue and organ damage. Vestronidase alfa-vjbk is a recombinant form of human GUS and is intended to provide exogenous GUS enzyme for uptake into cellular lysosomes." ([DailyMed: Mepsevii (vestronidase alfa) prescribing information, Ultragenyx Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=925d4e21-fd98-474d-a34d-a0b3558ed750), versjon av 2026-10-26; hentet 2026-11-19). Basert på kjent informasjon er vestronidase alfa en rekombinant beta-glukuronidase (GUSB) som bryter ned glykosaminoglykaner (GAG): dermatansulfat, heparansulfat og kondroitinsulfat. Effekten ved MPS VII er dokumentert.

Scheie syndrom (mild form av MPS I) skyldes mangel på enzymet IDUA, noe som gir opphopning av dermatan- og heparansulfat. Vestronidase alfa virker på de samme GAG-substratene, men i et nedstrøms trinn, og erstatter ikke det manglende IDUA-enzymet. Det direkte enzymatiske grunnlaget er derfor svakt. Den høye TxGNN-scoren (0.9990) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Flere av de andre prediksjonene er enda svakere:
- **Hurler syndrom (MPS IH)**: samme IDUA-problematikk som ved Scheie syndrom, og kun indirekte klinisk signal.
- **Sanfilippo syndrom (MPS III)**: dominert av CNS-sykdom. Vestronidase alfa er et stort intravenøst protein som passerer blod-hjerne-barrieren dårlig.
- **Øye- og nevromuskulære syndromer** (kamptodaktyli/myopi/fibrose av mediale rectus, ptose-stemmebåndsparalyse, ptose-strabisme-ektopiske pupiller, ptose-begrenset øyebevegelse-manglende tåreflekk, medfødt Horner syndrom): ingen identifiserbar mekanistisk kobling. Scorene fra TxGNN-modellen (deep learning) kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

---

## Klinisk studieevidens

For topprediksjonen (Scheie syndrom) er det for øyeblikket ingen relaterte kliniske studier registrert.

Den eneste kliniske studien i dataene gjelder en annen prediksjon (Hurler syndrom) og er kun indirekte relevant:

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04532047](https://clinicaltrials.gov/study/NCT04532047) | Fase 1 | Rekrutterer | 10 | PEARL: prenatal enzymerstatningsbehandling ved lysosomale lagringssykdommer; vurderer sikkerhet og gjennomførbarhet for mor og foster. Det er ikke bekreftet at vestronidase alfa inngår, og det foreligger ingen effektdata. |

---

## Litteraturevidens

For topprediksjonen (Scheie syndrom) finnes for øyeblikket ingen relatert litteratur.

Tre publikasjoner er knyttet til Sanfilippo syndrom i dataene, men de omhandler utelukkende vestronidase alfa ved MPS VII og er derfor kun indirekte evidens:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [32063397](https://pubmed.ncbi.nlm.nih.gov/32063397/) | 2020 | Langtidsstudie (sikkerhet og effekt) | Molecular Genetics and Metabolism | Tolv deltakere (8–25 år) fullførte en fase 3, randomisert, placebokontrollert studie (NCT02377921) med 4 mg/kg intravenøst; urin-GAG ble redusert betydelig. |
| [30467742](https://pubmed.ncbi.nlm.nih.gov/30467742/) | 2019 | PK/PD-modellering | Clinical Pharmacokinetics | Doseoptimalisering av vestronidase alfa ved MPS VII basert på tre studier. |
| [29478819](https://pubmed.ncbi.nlm.nih.gov/29478819/) | 2018 | Studiedesign | Molecular Genetics and Metabolism | «Blind Start»-design for å undersøke vestronidase alfa ved ultrasjelden MPS VII. |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004438 | Mepsevii | vestronidase alfa | Mucopolysaccharidosis VII | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-vestronidase_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Mepsevii (EMA-produktnummer EMEA/H/C/004438), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Mepsevii er indisert for behandling av ikke-nevrologiske manifestasjoner av mukopolysakkaridose VII (MPS VII; Slys sykdom).

Kilde: [Mepsevii — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/mepsevii-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004438; preparatomtale oppdatert 08/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-vestronidase_alfa-1 -->

## Sikkerhetsvurderinger

Det foreligger ingen sikkerhetsdata fra preparatomtalen i dataene som er satt sammen for denne rapporten, og ingen interaksjoner ble funnet. Se preparatomtalen for sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen for Scheie syndrom er kun modellbasert (L5). Det finnes ingen kliniske studier eller litteratur, og den mekanistiske koblingen er svak fordi vestronidase alfa ikke erstatter det manglende IDUA-enzymet.

<!-- review:begin no-lic-20261106-vestronidase_alfa-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Det finnes ingen kliniske studier eller litteratur, og den mekanistiske koblingen er svak fordi vestronidase alfa ikke erstatter det manglende IDUA-enzymet. I tillegg er den eneste norske godkjenningen avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-vestronidase_alfa-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme
- Prekliniske data eller studier som viser at GUSB gir nedbrytning av GAG ved IDUA-mangel
- Avklaring av om PEARL-studien (NCT04532047) inkluderer vestronidase alfa
- Vurdering av administrasjonsvei og tilgjengelighet i Norge

<!-- review:begin no-lic-20261106-vestronidase_alfa-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Vurdering av administrasjonsvei og tilgjengelighet i Norge, siden godkjenningen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-vestronidase_alfa-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «I tillegg er den eneste norske godkjenningen avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden godkjenningen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Mepsevii (vestronidase alfa) prescribing information, Ultragenyx Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=925d4e21-fd98-474d-a34d-a0b3558ed750) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Mepsevii lagt inn som sitat | Avsnitt med kilder lagt til | [Mepsevii — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/mepsevii-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

