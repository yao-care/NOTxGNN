---
layout: default
title: Treosulfan
parent: Kun modellprediksjon (L5)
nav_order: 435
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Treosulfan: predikert ny indikasjon Diabetisk katarakt (evidensnivå L5). Opprinnelig indikasjon: Hematopoetisk stamcelletransplantasjon"
monitor_inn: "TREOSULFAN"
predicted_indications: ["diabetic cataract"]
---

# Treosulfan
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

## Treosulfan: Fra hematopoetisk stamcelletransplantasjon til diabetisk katarakt
{: .text-alpha }

## Oppsummering i én setning

Treosulfan er et alkylerende middel som opprinnelig brukes som forbehandling (kondisjonering) før hematopoetisk stamcelletransplantasjon.
TxGNN-modellen predikerer at det kan ha effekt mot **diabetisk katarakt**, men det finnes foreløpig **0 kliniske studier** og **0 publikasjoner** som støtter denne retningen.
Prediksjonen er ren modellberegning, og det er faktisk holdepunkter som peker mot en mulig skaderisiko for linsen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hematopoetisk stamcelletransplantasjon |
| Predikert ny indikasjon | Diabetisk katarakt |
| TxGNN-prediksjonsscore | 0,9901 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Clinical Pharmacology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Treosulfan (uoffisiell oversettelse): «Treosulfan er et alkylerende middel. DNA-alkylering antas å være årsaken til de cytotoksiske virkningene av treosulfan. Treosulfan viste aktivitet som tømmer hematopoetiske stamceller, samt immunsuppressiv og antitumoral aktivitet i musemodeller for leukemi.» Engelsk originaltekst: "Treosulfan is an alkylating agent. DNA alkylation is thought to be responsible for the cytotoxic activities of treosulfan. Treosulfan showed hematopoietic stem cell depleting activity as well as immunosuppressive and antitumor activity in mouse models of leukemia." ([DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f), versjon av 2025-01-31; hentet 2026-11-19). Ut fra generell farmakologisk kunnskap er treosulfan et bifunksjonelt alkylerende middel. Det er et prodrug som omdannes til epoksidmellomprodukter som danner kryssbindinger i DNA, og det brukes i kondisjonering før stamcelletransplantasjon.

Diabetisk katarakt skyldes hovedsakelig aktivering av polyolveien (aldosereduktase og opphopning av sorbitol), oksidativt stress og glykering av proteiner i linsen. Det er ingen åpenbar mekanistisk kobling mellom DNA-alkylering og disse prosessene. Den høye TxGNN-scoren (0,9901) er kun en beregnet prediksjon og støttes ikke av noen studie eller litteratur.

Systemiske alkylerende midler og kondisjoneringsregimer er dessuten forbundet med økt risiko for katarakt (for eksempel etter total kroppsbestråling eller busulfanbasert kondisjonering). Dette taler mot nytte og reiser en mulig sikkerhetsbekymring.

---

## Evidens fra kliniske studier

Foreløpig er ingen relevante kliniske studier registrert.

---

## Litteraturevidens

Foreløpig finnes ingen relevant litteratur.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004751 | Trecondi | treosulfan | Hematopoietic Stem Cell Transplantation | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-treosulfan-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Merk: Legemidlet er markedsført, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-treosulfan-1 -->

---

<!-- review:begin no-lsmpc-20261225-treosulfan-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Trecondi (EMA-produktnummer EMEA/H/C/004751), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Treosulfan i kombinasjon med fludarabin er indisert som del av forbehandling (kondisjonering) før allogen hematopoetisk stamcelletransplantasjon (alloHSCT) hos voksne pasienter og hos pediatriske pasienter eldre enn én måned med malign eller ikke-malign sykdom.

Kilde: [Trecondi — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/trecondi-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004751; preparatomtale oppdatert 17/02/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-treosulfan-1 -->

## Sikkerhetsvurderinger

- **Katarakt som mulig bekymring**: Alkylerende midler og kondisjoneringsregimer er assosiert med økt kataraktrisiko, noe som er relevant ved en indikasjon som diabetisk katarakt.

Ut over dette bes du se preparatomtalen (pakningsvedlegget) for sikkerhetsinformasjon. Data om interaksjoner ble ikke funnet i de innsamlede dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på modellscore (L5) uten støtte fra kliniske studier, litteratur eller en plausibel mekanisme. Et cytotoksisk alkylerende middel er lite egnet for en kronisk, ikke-malign øyesykdom.

<!-- review:begin no-lic-20261201s-treosulfan-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Preparatet er markedsført i Norge, og 1 av 1 godkjenning er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-treosulfan-2 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA) fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Prekliniske data (f.eks. linsemodeller) som kan belyse en eventuell mekanistisk kobling
- Vurdering av kataraktrisiko og av om administrasjonsvei er forenlig med en øyeindikasjon

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Trecondi lagt inn som sitat | Avsnitt med kilder lagt til | [Trecondi — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/trecondi-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

