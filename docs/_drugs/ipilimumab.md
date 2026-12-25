---
layout: default
title: Ipilimumab
parent: Kun modellprediksjon (L5)
nav_order: 223
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ipilimumab: predikert ny indikasjon Choroideremi (evidensnivå L5). Opprinnelig indikasjon: Melanom, nyrecellekarsinom, ikke-småcellet lungekreft…"
monitor_inn: "IPILIMUMAB"
predicted_indications: ["choroideremia"]
---

# Ipilimumab
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **1** stk.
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

## Ipilimumab: Fra melanom til choroideremi
{: .text-alpha }

## Oppsummering

Ipilimumab er et antistoff mot CTLA-4 som brukes i kreftbehandling, blant annet ved melanom, nyrecellekarsinom, ikke-småcellet lungekreft, malignt mesoteliom og kolorektal kreft. TxGNN-modellen forutsier at det kan ha effekt ved **choroideremi**, en arvelig netthinnesykdom, med en svært høy modellscore. Det finnes imidlertid **ingen kliniske studier og ingen publikasjoner** som støtter denne prediksjonen, så den er foreløpig rent modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Melanom, nyrecellekarsinom, ikke-småcellet lungekreft, malignt mesoteliom, kolorektal kreft |
| Predikert ny indikasjon | Choroideremi |
| TxGNN-prediksjonsscore | 0,9906 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold (avvent) |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ipilimumab er et antistoff som blokkerer CTLA-4. Dermed fjernes bremsen på T-cellene, og kroppens immunforsvar kan angripe kreftceller kraftigere. Mekanismen er godt etablert ved melanom.

Choroideremi er en X-bundet arvelig netthinnedegenerasjon som skyldes tap av funksjon i genet *CHM* (REP1). Sykdommen drives verken av immunsystemet eller av tumorbiologi. Vi ser derfor ingen plausibel mekanistisk forbindelse mellom ipilimumabs virkning og sykdomsårsaken. Den høye TxGNN-scoren (0,9906) ser ut til å være en artefakt i modellen uten biologisk støtte.

Ipilimumab kan dessuten gi immunrelaterte bivirkninger, blant annet uveitt (øyebetennelse). Hos pasienter med en netthinne som allerede degenererer, kan dette forverre tilstanden.

---

## Evidens fra kliniske studier

Foreløpig er det ikke registrert noen relaterte kliniske studier av ipilimumab ved choroideremi.

---

## Litteraturevidens

Foreløpig finnes det ingen relatert litteratur om ipilimumab ved choroideremi.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002213 | Yervoy | Ipilimumab | Melanoma; Carcinoma, Renal Cell; Carcinoma, Non-Small-Cell Lung; Mesothelioma, Malignant; Colorectal Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-ipilimumab-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Yervoy (EMA-produktnummer EMEA/H/C/002213), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Melanom
> YERVOY som monoterapi eller i kombinasjon med nivolumab, er indisert til behandling av avansert (inoperabel eller metastatisk) melanom hos voksne og ungdom som er 12 år og eldre (se pkt. 4.4).

Kilde: [Yervoy — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/yervoy-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002213; preparatomtale oppdatert 24/06/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-ipilimumab-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Immunterapi (immunsjekkpunkthemmer, anti-CTLA-4), ikke et klassisk cytotoksisk middel |
| Risiko for myelosuppresjon | Lav som direkte effekt. Immunrelaterte blodforandringer kan forekomme |
| Emetogenisitet | Lav |
| Overvåkingspunkter | Blodstatus, lever- og nyrefunksjon, skjoldbruskkjertel- og binyrefunksjon, samt tegn på immunrelaterte bivirkninger (hud, tarm, lever, øyne) |
| Håndteringsbeskyttelse | Se preparatomtalen og lokale retningslinjer for håndtering av kreftlegemidler |

---

## Sikkerhetsmomenter

- **Immunrelaterte bivirkninger:** Ipilimumab kan gi immunrelaterte bivirkninger, blant annet uveitt. Dette er særlig bekymringsfullt ved en netthinnesykdom som choroideremi.
- **Legemiddelinteraksjoner:** Det er registrert 100 interaksjoner. Et utvalg:
  - **Alvorlig (Major):** Antikoagulantia og trombinhemmere, blant annet apiksaban, betriksaban, bivalirudin, dalteparin, desirudin, edoksaban, argatroban og danaparoid.
  - **Moderat:** Kortikosteroider (hydrokortison, triamcinolon, deksametason, betametason, budesonid, prednisolon, prednison), metronidazol, tinidazol, naltrekson, rosuvastatin og simvastatin.

---

## Konklusjon og neste steg

**Beslutning: Hold (avvent)**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore, uten kliniske studier, litteratur eller biologisk forklaring. Sykdommen er ikke immun- eller tumordrevet, og de immunrelaterte bivirkningene (som uveitt) kan skade netthinnen ytterligere.

<!-- review:begin no-lic-20261106-ipilimumab-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Sykdommen er ikke immun- eller tumordrevet, og de immunrelaterte bivirkningene (som uveitt) kan skade netthinnen ytterligere. Ipilimumabs tillatelse i Norge er dessuten avregistrert.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-ipilimumab-1 -->

**For å gå videre kreves følgende:**
- Prekliniske data eller mekanistiske studier som kan vise en biologisk kobling mellom CTLA-4-blokkade og choroideremi
- Vurdering av netthinnesikkerhet, særlig risiko for uveitt
- Detaljerte data om virkningsmekanisme og preparatomtale (advarsler og kontraindikasjoner)

**Merknad:** For en annen prediksjon i samme analyse, **ikke-kutant melanom** (som uveale og mukosale melanomer), er evidensen bedre. Der finnes fase 2-studier av nivolumab pluss ipilimumab ved uvealt melanom (NCT02626962, n=52). Det er imidlertid en subtypeutvidelse av en eksisterende indikasjon og ikke en reell repurposing. Den kan vurderes separat, med forbehold om subtypespesifikk effekt og overvåking av immunrelaterte bivirkninger.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om.

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Ipilimumabs tillatelse i Norge er dessuten avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-12 | Tabell: Yervoy (EMEA/H/C/002213) er godkjent, ikke avregistrert | Erstattet av den programgenererte lisenstabellen (tidligere: Rettet) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Yervoy lagt inn som sitat | Avsnitt med kilder lagt til | [Yervoy — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/yervoy-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

