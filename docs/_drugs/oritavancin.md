---
layout: default
title: Oritavancin
parent: Kun modellprediksjon (L5)
nav_order: 299
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Oritavancin: predikert ny indikasjon Bacteroidaceae-infeksjon (evidensnivå L5). Opprinnelig indikasjon: Bløtvevsinfeksjoner"
monitor_inn: "ORITAVANCIN"
predicted_indications: ["Bacteroidaceae infectious disease", "ophthalmic herpes zoster", "Mycoplasma pneumoniae pneumonia"]
---

# Oritavancin
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **3** stk.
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

## Oritavancin: Fra bakterielle hud- og bløtdelsinfeksjoner til Bacteroidaceae-infeksjon
{: .text-alpha }

## Sammendrag i én setning

Oritavancin er et lipoglykopeptid-antibiotikum som opprinnelig brukes mot bakterielle hud- og bløtdelsinfeksjoner.
TxGNN-modellen predikerer at det kan være effektivt mot **Bacteroidaceae-infeksjon**, men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** i de innsamlede dataene som støtter denne retningen. Prediksjonen er mekanistisk lite plausibel og bør betraktes som et rent modellresultat.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Bløtvevsinfeksjoner; bakterielle hudsykdommer |
| Predikert ny indikasjon | Bacteroidaceae-infeksjon |
| TxGNN-prediksjonsscore | 0,9948 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Oritavancin (uoffisiell oversettelse): «Oritavancin er et antibakterielt legemiddel. […] Oritavancin har tre virkningsmekanismer: (i) hemming av transglykosyleringstrinnet (polymeriseringstrinnet) i cellevegg-biosyntesen ved binding til stammepeptidet i peptidoglykanforløpere; (ii) hemming av transpeptideringstrinnet (kryssbindingstrinnet) i cellevegg-biosyntesen ved binding til de peptidbroende segmentene i celleveggen; og (iii) forstyrrelse av integriteten til bakteriemembranen, noe som fører til depolarisering, permeabilisering og celledød. Disse ulike mekanismene bidrar til den konsentrasjonsavhengige baktericide aktiviteten til oritavancin.» Engelsk originaltekst: "Oritavancin is an antibacterial drug. […] Oritavancin has three mechanisms of action: (i) inhibition of the transglycosylation (polymerization) step of cell wall biosynthesis by binding to the stem peptide of peptidoglycan precursors; (ii) inhibition of the transpeptidation (crosslinking) step of cell wall biosynthesis by binding to the peptide bridging segments of the cell wall; and (iii) disruption of bacterial membrane integrity, leading to depolarization, permeabilization, and cell death. These multiple mechanisms contribute to the concentration-dependent bactericidal activity of oritavancin." ([DailyMed: Orbactiv (oritavancin) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff09a726-9f9b-4e30-b509-396781293220), versjon av 2026-09-15; hentet 2026-11-19). Basert på kjent farmakologi er oritavancin et lipoglykopeptid som hemmer celleveggsyntesen hos grampositive bakterier ved å binde D-Ala-D-Ala (og D-Ala-D-Lac) i peptidoglykanforløpere, og i tillegg forstyrrer membranintegriteten.

Bacteroidaceae (for eksempel *Bacteroides*-arter) er gramnegative anaerobe bakterier med en ytre membran som glykopeptider vanligvis ikke trenger gjennom. Den høye TxGNN-scoren (0,9948) har derfor ikke noen plausibel mekanistisk støtte. Scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

Til sammenligning er også de to neste predikerte indikasjonene mekanistisk problematiske:
- **Oftalmisk herpes zoster** (score 0,9903): Forårsakes av et DNA-virus, og oritavancin har ingen kjent antiviral virkning.
- **Mycoplasma pneumoniae-pneumoni** (score 0,9901): *Mycoplasma* mangler cellevegg, så celleveggshemmere som oritavancin er iboende uvirksomme.

---

## Evidens fra kliniske studier

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/003785 | Tenkasi (previously Orbactiv) | oritavancin (diphosphate) | Soft Tissue Infections; Skin Diseases, Bacterial | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-oritavancin-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og 1 av 1 markedsføringstillatelser er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-oritavancin-1 -->

---

<!-- review:begin no-lsmpc-20261225-oritavancin-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Tenkasi (previously Orbactiv) (EMA-produktnummer EMEA/H/C/003785), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Tenkasi er indisert til behandling av akutte bakterielle infeksjoner i hud og hudstruktur (acute bacterial skin and skin structure infections, ABSSSI) hos voksne og pediatriske pasienter i alderen 3 måneder og eldre (se pkt. 4.2, 4.4 og 5.1).

Kilde: [Tenkasi (previously Orbactiv) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tenkasi-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/003785; preparatomtale oppdatert 10/11/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-oritavancin-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Det er funnet 38 registrerte interaksjoner. Blant de viktigste:
  - **Alvorlig (Major)**: Heparin
  - **Moderat**: warfarin, tikagrelor, fostamatinib, kobicistat, etinylestradiol, hydrokodon, abemasiklib, acalabrutinib, alpelisib, brigatinib, kabozantinib, krizotinib, pikosulfat, nitisinon, makimorelin, prazikvantel, elagoliks, osilodrostat
  - **Mindre (Minor)**: bortezomib

  Interaksjonene med heparin, warfarin og tikagrelor er særlig relevante fordi de gjelder blødnings- og koagulasjonsforhold.

Se preparatomtalen for øvrig sikkerhetsinformasjon, som advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen har kun modellstøtte (L5) uten kliniske studier eller litteratur, og virkningsmekanismen taler imot aktivitet mot gramnegative anaerober som Bacteroidaceae.

<!-- review:begin no-lic-20261201s-oritavancin-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Produktet er markedsført i Norge med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-oritavancin-2 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner fra DMP for sikkerhetsscreening
- Detaljerte data om virkningsmekanisme (MOA)
- *In vitro*-data på følsomhet hos *Bacteroides*-arter (MIC-verdier) for å vurdere om det finnes noen reell aktivitet
- Avklaring av markedsstatus og tilgjengelige administrasjonsveier i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Orbactiv (oritavancin) prescribing information, Melinta Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff09a726-9f9b-4e30-b509-396781293220) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Tenkasi (previously Orbactiv) lagt inn som sitat | Avsnitt med kilder lagt til | [Tenkasi (previously Orbactiv) — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/tenkasi-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

