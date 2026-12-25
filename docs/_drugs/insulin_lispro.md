---
layout: default
title: Insulin Lispro
parent: Kun modellprediksjon (L5)
nav_order: 221
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Insulin Lispro: predikert ny indikasjon Autoimmun oophoritt (evidensnivå L5). Opprinnelig indikasjon: Diabetes mellitus"
monitor_inn: "INSULIN LISPRO"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "pancreatic agenesis", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
---

# Insulin Lispro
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

## Insulin lispro: Fra diabetes mellitus til autoimmun oophoritt
{: .text-alpha }

## Oppsummering i én setning

Insulin lispro er et hurtigvirkende insulinanalog som opprinnelig brukes til behandling av diabetes mellitus. TxGNN-modellen predikerer at det kan ha effekt ved **autoimmun oophoritt**, men det finnes **ingen kliniske studier og ingen publikasjoner** som støtter denne prediksjonen. Prediksjonen er derfor ren modellberegning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Diabetes mellitus |
| Predikert ny indikasjon | Autoimmun oophoritt |
| TxGNN-prediksjonsscore | 0,9978 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 5 av 5) |
| Antall godkjenninger | 5 (gyldige: 5) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Insulin Lispro (uoffisiell oversettelse): «Regulering av glukosemetabolismen er den primære aktiviteten til insuliner og insulinanaloger, inkludert insulin lispro-produkter. Insuliner senker blodglukosen ved å stimulere perifert glukoseopptak i skjelettmuskulatur og fett, og ved å hemme glukoseproduksjonen i leveren.» Engelsk originaltekst: "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin lispro products. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0), versjon av 2026-09-03; hentet 2026-11-19). Basert på kjent informasjon er insulin lispro et hurtigvirkende insulinanalog, og effekten ved diabetes mellitus er godt dokumentert gjennom metabolsk blodsukkerregulering.

Det finnes imidlertid ingen klar mekanistisk kobling til autoimmun oophoritt. Tilstanden innebærer immunmediert skade på eggstokkene, og insulinets metabolske virkning har ingen kjent sykdomsmodifiserende rolle her. En eventuell sammenheng er indirekte, for eksempel gjennom autoimmune polyglandulære syndromer som også omfatter type 1-diabetes. Den høye scoren bør derfor tolkes som en beregningsmessig prediksjon, ikke som et biologisk signal.

Andre prediksjoner med høy score i analysen er stort sett også av indirekte art:
- **Pankreasagenesi**: Insulinerstatning er standard behandling for den diabetiske fenotypen, men dette er erstatningsterapi og ikke ekte repurposing. Den ene funnede artikkelen (oversikt over insulinbehandling ved type 2-diabetes, 2002) er kun indirekte relevant.
- **Thiaminresponsivt syndrom, klassisk stiff person-syndrom og fokalt stiff limb-syndrom**: Koblingen går via samtidig diabetes eller anti-GAD-autoimmunitet, ikke via insulinets effekt på selve sykdommen.
- **Opsismodysplasi**: INPPL1 (SHIP2) regulerer insulin/PI3K-signalering negativt, noe som gir en mulig koblingsvei, men effektretningen er uklar.
- **Legemiddelindusert lokalisert lipodystrofi, sentrifugal lipodystrofi og trykkindusert lokalisert lipoatrofi**: Insulininjeksjon kan i seg selv forårsake lokal lipodystrofi. Dette er en bivirkning og ikke en terapeutisk mulighet.

---

## Klinisk studiedokumentasjon

For tiden er det ingen relaterte kliniske studier registrert.

---

## Litteraturdokumentasjon

For den prioriterte prediksjonen (autoimmun oophoritt) foreligger det for tiden ingen relatert litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000088 | Humalog | insulin lispro | Diabetes Mellitus | Gyldig |
| EMEA/H/C/000393 | Liprolog | insulin lispro | Diabetes Mellitus | Gyldig |
| EMEA/H/C/004303 | Insulin lispro Sanofi | insulin lispro | Diabetes Mellitus | Gyldig |
| EMEA/H/C/005037 | Lyumjev (previously Liumjev) | insulin lispro | Diabetes Mellitus | Gyldig |
| EMEA/H/C/006158 | Bysumlog | insulin lispro | Diabetes Mellitus | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261125-insulin_lispro-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Alle fire godkjenningene er gyldige, og legemidlet er markedsført.» Rettet: ifølge EMAs data om sentrale EU-godkjenninger (2026-11-25) er også Bysumlog (EMEA/H/C/006158) godkjent, så antallet fire stemmer ikke lenger. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Oppdatert 2026-12-01: faste antall og statuser for godkjenningene er fjernet; oppdatert status står i hurtigoversikten og i lisenstabellen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261125-insulin_lispro-1 -->

---

<!-- review:begin no-lsmpc-20261225-insulin_lispro-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Bysumlog (EMA-produktnummer EMEA/H/C/006158), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Til behandling av voksne og barn med diabetes mellitus som krever insulin for å opprettholde normal glukose homøostase. Bysumlog er også indisert til initiell stabilisering av diabetes mellitus.

Kilde: [Bysumlog — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/bysumlog-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/006158; preparatomtale oppdatert 02/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-insulin_lispro-1 -->

## Sikkerhetsvurderinger

**Legemiddelinteraksjoner**: Interaksjonssøket er fullført og viser totalt 100 registrerte interaksjoner. Av disse er 20 oppført i de innsamlede dataene, og de fleste er av moderat alvorlighetsgrad. Eksempler:
- **Moderat**: fenylefrin, acebutolol, acetazolamid, formoterol, pseudoefedrin, doksycyklin, adrenalin, levonorgestrel, hydrokortison, albiglutid, salbutamol, etanol, hydroklortiazid, alogliptin, metformin, østradiol, alpelisib, etinyløstradiol
- **Mindre alvorlig**: topisk hydrokortison, topisk alklometason

Mange av disse påvirker blodsukkeret og kan forsterke eller svekke insulineffekten. Dette bør vurderes ved samtidig bruk.

**Annen sikkerhetsmerknad**: Insulin kan forårsake lokal lipodystrofi (lipohypertrofi/lipoatrofi) på injeksjonssteder. Dette er relevant for tolkningen av flere av prediksjonene over.

For øvrig sikkerhetsinformasjon, se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen om autoimmun oophoritt bygger kun på modellscore (L5), uten kliniske studier, litteratur eller en klar mekanistisk kobling. Ingen av de øvrige predikerte indikasjonene representerer reell repurposing, da de enten er standard diabetesbehandling eller knyttet til bivirkninger. I tillegg er legemidlet markedsført i Norge med gyldige godkjenninger.

<!-- review:begin no-lic-20261125-insulin_lispro-2 -->

> **Kontrollrettelse (2026-11-25)**: Opprinnelig sto det: «markedsført i Norge med fire gyldige godkjenninger.» Rettet: ifølge EMAs data om sentrale EU-godkjenninger (2026-11-25) er også Bysumlog (EMEA/H/C/006158) godkjent, så antallet fire stemmer ikke lenger. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261125-insulin_lispro-2 -->

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA)
- Sikkerhetsopplysninger fra preparatomtalen (advarsler og kontraindikasjoner)
- Prekliniske eller kliniske data som viser en faktisk effekt ved autoimmun oophoritt
- Avklaring av markedsstatus og tilgjengelige administrasjonsveier i Norge

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0) |
| 2026-12-01 | Rettet: «Alle fire godkjenningene» → uten antall | Rettet (revidert 2026-12-01; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-25 | Rettet: «fire gyldige godkjenninger» → uten antall | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Bysumlog lagt inn som sitat | Avsnitt med kilder lagt til | [Bysumlog — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/bysumlog-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

