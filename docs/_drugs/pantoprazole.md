---
layout: default
title: Pantoprazole
parent: Kun modellprediksjon (L5)
nav_order: 311
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "PANTOPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: predikert ny indikasjon Duodenal obstruction (evidensnivå L5). Opprinnelig indikasjon: Gastroesophageal Reflux"
---

# Pantoprazole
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

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## Oppsummering i én setning

Pantoprazol er en protonpumpehemmer som opprinnelig brukes mot **gastroøsofageal reflukssykdom**. TxGNN-modellen predikerer at legemidlet også kan være effektivt ved **aktiv magesårsykdom (active peptic ulcer disease)**, og denne retningen støttes av **1 fullført fase 3-studie** og **19 publikasjoner** i datamaterialet som er sammenstilt for denne rapporten. Indikasjonen ligger mekanistisk svært nær den opprinnelige, så dette er nærmere en tilstøtende bruk enn reell omposisjonering.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Gastroesophageal Reflux |
| Predikert ny indikasjon | Duodenal obstruction |
| TxGNN-prediksjonsscore | 0.9921 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 3 av 3) |
| Antall godkjenninger | 3 (gyldige: 3) |
| Anbefalt beslutning | Proceed with Guardrails (fortsett med forbehold) |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Pantoprazole (uoffisiell oversettelse): «Pantoprazol er en PPI som hemmer det siste trinnet i produksjonen av magesyre ved å binde seg kovalent til (H +, K + )-ATPase-enzymsystemet på den sekretoriske overflaten av parietalcellene i magesekken. Denne effekten fører til hemming av både basal og stimulert magesyresekresjon, uavhengig av stimulus.» Engelsk originaltekst: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), versjon av 2026-11-06; hentet 2026-11-19). Likevel er pantoprazol kjent som en protonpumpehemmer (PPI): den hemmer irreversibelt det gastriske H+/K+-ATPase-enzymet (protonpumpen) i parietalcellene og reduserer dermed syresekresjonen. Dette er det etablerte farmakologiske grunnlaget for behandling av syrerelaterte sykdommer.

Gastroøsofageal reflukssykdom og magesår er begge syremedierte tilstander. Dermed er syrehemming mekanistisk direkte relevant for sårtilheling. Det betyr også at den predikerte indikasjonen i praksis ligger tett opp mot den opprinnelige, og at prediksjonen er biologisk godt begrunnet.

---

## Klinisk studieevidens

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Fase 3 | Fullført | 323 | Randomisert, dobbeltblind, aktivt kontrollert multisenterstudie som sammenligner ilaprazol og pantoprazol i trippelterapi (7 dager) for eradikasjon av H. pylori hos pasienter med magesår og/eller tolvfingertarmsår |

Merk: Tittelen er avkortet, så nøyaktig komparator og populasjon bør verifiseres. Ytterligere studier ble funnet for beslektede indikasjoner (se rapportens konklusjon), men er ikke listet her.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | Systematisk oversikt/nettverksmetaanalyse | Am J Gastroenterol | Sammenligning av P-CAB og PPI ved grad C/D øsofagitt |
| [38384180](https://pubmed.ncbi.nlm.nih.gov/38384180/) | 2024 | RCT | Gut and Liver | Tegoprazan mot sår etter endoskopisk reseksjon, med PPI som komparatorkontekst |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Sammenlignende studie | Am J Gastroenterol | Pantoprazol versus ranitidin ved duodenalsår i Brasil |
| [15244210](https://pubmed.ncbi.nlm.nih.gov/15244210/) | 2003 | Sammenlignende studie | Hepato-gastroenterology | Lansoprazol versus pantoprazol ved aktivt duodenalsår og H. pylori-eradikasjon |
| [19938880](https://pubmed.ncbi.nlm.nih.gov/19938880/) | 2009 | Oversikt | Clin Drug Investig | Pantoprazol som PPI; ingen kjente legemiddelinteraksjoner i en rekke interaksjonsstudier |
| [15989651](https://pubmed.ncbi.nlm.nih.gov/15989651/) | 1997 | Oversikt | Expert Opin Investig Drugs | Raskere smertelindring og sårtilheling enn med H2-antagonister |
| [21534455](https://pubmed.ncbi.nlm.nih.gov/21534455/) | 2011 | Oversikt | Medicinski arhiv | PPI-er i behandling av reflukssykdom |
| [11060758](https://pubmed.ncbi.nlm.nih.gov/11060758/) | 2000 | Oversikt | Expert Opin Investig Drugs | Nye tilnærminger til behandling av mage- og tolvfingertarmsår |
| [16961157](https://pubmed.ncbi.nlm.nih.gov/16961157/) | 2006 | Oversikt | Int J Clin Pharmacol Ther | Klinisk betydning av CYP2C19-polymorfi for PPI-effekt |
| [38652367](https://pubmed.ncbi.nlm.nih.gov/38652367/) | 2024 | Dyrestudie | Inflammopharmacology | Pantoprazol kombinert med mesenkymale stamceller ved eksperimentelt magesår hos rotter |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001013 | Pantozol Control | pantoprazole | Gastroesophageal Reflux | Gyldig |
| EMEA/H/C/001097 | Controloc Control | pantoprazole | Gastroesophageal Reflux | Gyldig |
| EMEA/H/C/001098 | Somac Control | pantoprazole | Gastroesophageal Reflux | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-pantoprazole-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Controloc Control (EMA-produktnummer EMEA/H/C/001097), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> CONTROLOC Control er indisert for korttidsbehandling av reflukssymptomer (f.eks. halsbrann, sure oppstøt) hos voksne.

Kilde: [Controloc Control — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/controloc-control-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001097; preparatomtale oppdatert 25/05/2023; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-pantoprazole-1 -->

## Sikkerhetsmomenter

- **Kontraindikasjoner fra kunnskapsgraf (ikke preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter pantoprazol til osteoporose, postmenopausal osteoporose, benbrudd og pernisiøs anemi. Dette er signaler fra modellen og må verifiseres mot preparatomtalen.
- **Legemiddelinteraksjoner:** 100 interaksjoner er registrert. Eksempler på alvorlige (Major): akalabrutinib og atazanavir. Eksempler på moderate: hydroklortiazid, atorvastatin, fenofibrat, amfotericin B, amikacin, bosutinib og bumetanid. Eksempler på lette (Minor): acetylsalisylsyre og cyanokobalamin.
- **Andre forbehold fra evidensgrunnlaget:** variasjon i CYP2C19-metabolisme og langtidssikkerhet ved PPI-bruk.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Proceed with Guardrails (fortsett med forbehold)**

**Begrunnelse:**
- Det finnes en fullført fase 3-RCT (NCT02084420) og flere sammenlignende studier mot ranitidin og famotidin for sårtilheling. Indikasjonen er imidlertid i praksis en etablert syrerelatert bruk, ikke ny omposisjonering.

**Andre predikerte indikasjoner (for oversikt):**
- Duodenalsår (L1, Proceed with Guardrails): flere studier, bl.a. NCT00843063 (famotidin vs pantoprazol, n=161) og NCT00374101 (n=450), samt RCT-er mot ranitidin.
- Gastrojejunalt sår (L4) og perforert magesår (L3): kun indirekte evidens; forskningsspørsmål.
- Duodenogastrisk refluks (L3): små fysiologiske studier; forskningsspørsmål.
- Duodenal obstruksjon (L5): ingen tydelig mekanistisk kobling; Hold.

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (kritisk datagap som blokkerer sikkerhetsscreening).
- Data om virkningsmekanisme fra DrugBank.
- Avklaring av markedsstatus i relevant jurisdiksjon.
- Verifisering av NCT02084420 (komparator og populasjon).
- Plan for oppfølging av interaksjoner, CYP2C19-variasjon og langtidssikkerhet.

<!-- review:begin no-lic-20261106-pantoprazole-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av markedsstatus (avregistrerte godkjenninger) i relevant jurisdiksjon.» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-pantoprazole-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «(avregistrerte godkjenninger)» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Controloc Control lagt inn som sitat | Avsnitt med kilder lagt til | [Controloc Control — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/controloc-control-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

