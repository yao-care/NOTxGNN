---
layout: default
title: Entecavir
parent: Kun modellprediksjon (L5)
nav_order: 153
drugbank_id: DB00442
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "ENTECAVIR"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
description: "Entecavir: predikert ny indikasjon Kronisk hepatitt C-virusinfeksjon (chronic hepatitis C virus infection) (evidensnivå L5). Opprinnelig indikasjon: Hepatitis B"
---

# Entecavir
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

## Entecavir: Kronisk hepatitt C-virusinfeksjon (chronic hepatitis C virus infection)
{: .text-alpha }

## Oppsummering

Entekavir er en guanosin-nukleosidanalog som hemmer DNA-polymerasen til hepatitt B-viruset. TxGNN-modellen predikerer at legemidlet kan være aktuelt ved **kronisk hepatitt C-virusinfeksjon (chronic hepatitis C virus infection)**. Dataene som er samlet inn for denne rapporten inneholder **2 kliniske studier** og **20 publikasjoner**, men ingen av dem undersøker entekavir som behandling av selve hepatitt C. Evidensnivået er derfor **L5**.

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hepatitis B; Hepatitis B, Chronic |
| Predikert ny indikasjon | Kronisk hepatitt C-virusinfeksjon (chronic hepatitis C virus infection) |
| TxGNN-prediksjonsscore | 0.9998 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 3 av 3) |
| Antall godkjenninger | 3 (gyldige: 3) |
| Anbefalt beslutning | Hold |

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Entecavir (uoffisiell oversettelse): «Entekavir er et antiviralt legemiddel mot hepatitt B-virus. […] Entekavir, en deoksyguanosin-nukleosidanalog med aktivitet mot HBV revers transkriptase (rt), fosforyleres effektivt til den aktive trifosfatformen, som har en intracellulær halveringstid på 15 timer. Ved å konkurrere med det naturlige substratet deoksyguanosintrifosfat hemmer entekavirtrifosfat funksjonelt alle tre aktivitetene til HBV revers transkriptase: basepriming, revers transkripsjon av den negative tråden fra pregenomisk budbringer-RNA og syntese av den positive tråden av HBV-DNA.» Engelsk originaltekst: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), versjon av 2019-11-06; hentet 2026-11-19). Ut fra kjent farmakologi hemmer entekavir hepatitt B-virusets polymerase (priming, revers transkripsjon og DNA-syntese).

Hepatitt C-viruset er et RNA-virus som replikerer via NS5B RNA-avhengig RNA-polymerase. Det finnes dermed ingen sannsynlig direkte antiviral mekanisme for entekavir mot hepatitt C. Den høye prediksjonsscoren gjenspeiler trolig at hepatittvirusene ligger nær hverandre i modellens nettverk, ikke reell aktivitet mot hepatitt C.

Studiene som er koblet til prediksjonen gjelder samtidig infeksjon med hepatitt C og B. Her virker entekavir på hepatitt B-komponenten, for å forebygge reaktivering av hepatitt B under behandling med direktevirkende antivirale midler (DAA) mot hepatitt C. Det er ikke dokumentasjon på effekt mot hepatitt C.

## Kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Fase 2/3 | Fullført | 23 | Prospektiv studie av forekomst og risikofaktorer for reaktivering av hepatitt B under DAA-behandling mot hepatitt C ved samtidig infeksjon. Hepatitt C-behandlingen er DAA, ikke entekavir. |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | Ikke fasedelt (NA) | Ukjent | 60 | Tre-armet, åpen, randomisert studie av om profylakse med nukleos(t)idanalog (24 uker mot 12 uker) forebygger klinisk reaktivering av hepatitt B under DAA-behandling. Effekten gjelder hepatitt B, ikke hepatitt C. |

## Litteratur

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | RCT | Clin Gastroenterol Hepatol | Randomisert studie: entekavir forebygger reaktivering av hepatitt B under DAA-behandling ved samtidig hepatitt B/C-infeksjon. |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Oversikt | Expert Opin Pharmacother | Fremskritt i behandling av samtidig hepatitt B/C-infeksjon. |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Kohort | Viruses | Reaktivering av hepatitt C hos anti-HCV-positive pasienter med kronisk hepatitt B under antiviral behandling mot B. |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | Kohort | J Gastroenterol Hepatol | Risiko for reaktivering av hepatitt B under DAA-behandling mot hepatitt C. |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | Kohort | Digestive Diseases | Forekomst og forløp av hepatitt B-reaktivering under DAA-behandling mot hepatitt C. |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Oversikt | Minerva Gastroenterol Dietol | Antivirale midler mot hepatitt B og C og effekter på nyrefunksjon. |
| [32173307](https://pubmed.ncbi.nlm.nih.gov/32173307/) | 2020 | Oversikt | Clin Res Hepatol Gastroenterol | Behandling av virushepatitt B og C hos barn. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Oversikt | Wien Med Wochenschr | Gjeldende behandling og framtidsutsikter ved kronisk hepatitt B og C. |
| [35327336](https://pubmed.ncbi.nlm.nih.gov/35327336/) | 2022 | Oversikt | Biomedicines | Behandling av kronisk virushepatitt (B, C og D). |
| [17033303](https://pubmed.ncbi.nlm.nih.gov/17033303/) | 2002 | Oversikt | Curr Opin Gastroenterol | Generell oversikt over virushepatitt. |

## Informasjon om det norske markedet

Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen nedenfor.

<!-- review:begin no-lic-20261201s-entecavir-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført. Alle tre registrerte tillatelser er gyldige.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-entecavir-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000623 | Baraclude | Entecavir | Hepatitis B, Chronic | Gyldig |
| EMEA/H/C/004377 | Entecavir Viatris (previously Entecavir Mylan) | entecavir monohydrate | Hepatitis B | Gyldig |
| EMEA/H/C/004458 | Entecavir Accord | Entecavir | Hepatitis B, Chronic | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lsmpc-20261225-entecavir-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Baraclude (EMA-produktnummer EMEA/H/C/000623), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Baraclude er indisert for behandling av kronisk hepatitt B-virusinfeksjon (HBV) (se pkt. 5.1) hos voksne med:
> ▪ kompensert leversykdom og tegn på aktiv viral replikasjon, vedvarende forhøyede serumalaninaminotransferase (ALAT)-nivåer og histologiske tegn på aktiv inflammasjon og/eller fibrose.

Kilde: [Baraclude — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/baraclude-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000623; preparatomtale oppdatert 03/12/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-entecavir-1 -->

## Sikkerhetsvurderinger

Det er ikke funnet data fra pakningsvedlegg om advarsler eller kontraindikasjoner. Se preparatomtalen for slik informasjon.

**Legemiddelinteraksjoner:** Det er registrert 44 interaksjoner. Alle de som er listet i dataene har moderat alvorlighetsgrad. Blant de viktigste er:
- Metformin
- Famotidin, ranitidin og cimetidin
- Amfotericin B (inkludert lipidkompleks, kolesterylsulfat og liposomal formulering)
- Vankomycin, kanamycin, neomycin og polymyksin B
- Levofloksacin og amoksicillin
- Mesalazin, balsalazid, olsalazin og sulfasalazin
- Orlistat

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
- Ingen studie undersøker entekavir som behandling av hepatitt C. Den randomiserte studien bruker entekavir til å forebygge reaktivering av hepatitt B under hepatitt C-behandling.
- Det finnes heller ingen plausibel direkte mekanisme mot hepatitt C-viruset. Prediksjonen holdes derfor på evidensnivå L5.

**For å gå videre kreves følgende:**
- Laboratoriedata eller prekliniske data som viser eventuell aktivitet mot hepatitt C-virus.
- Avklaring av virkningsmekanisme.
- Hvis målet er samtidig infeksjon, må det formuleres som kontroll av hepatitt B ved siden av DAA-behandling, ikke som behandling av hepatitt C.
- Sikkerhetsdata fra preparatomtalen, inkludert vurdering av interaksjoner.

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-01 | «markedsført, … gyldige» → henvisning til hurtigoversikt og tabell | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Baraclude lagt inn som sitat | Avsnitt med kilder lagt til | [Baraclude — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/baraclude-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

