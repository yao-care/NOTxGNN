---
layout: default
title: Regadenoson
parent: Kun modellprediksjon (L5)
nav_order: 351
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Regadenoson: predikert ny indikasjon Anafylaksi (evidensnivå L5). Opprinnelig indikasjon: Myokardperfusjonsavbildning"
monitor_inn: "REGADENOSON"
predicted_indications: ["anaphylaxis", "food-dependent exercise-induced anaphylaxis", "esotropia", "pseudoallergy"]
---

# Regadenoson
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Regadenoson: Fra myokardperfusjonsavbildning til anafylaksi
{: .text-alpha }

## Oppsummering i én setning

Regadenoson er en selektiv A2A-adenosinreseptoragonist som opprinnelig brukes som diagnostisk middel ved myokardperfusjonsavbildning (MPI).
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **anafylaksi**,
men det finnes foreløpig **0 kliniske studier** og **0 publikasjoner** som støtter denne retningen. Prediksjonen er rent beregningsbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Myokardperfusjonsavbildning |
| Predikert ny indikasjon | Anafylaksi |
| TxGNN-prediksjonsscore | 0,9985 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Regadenoson (uoffisiell oversettelse): «Regadenoson er en agonist med lav affinitet (K i ≈ 1,3 µM) for A 2A -adenosinreseptoren, med minst 10 ganger lavere affinitet for A 1 -adenosinreseptoren (K i > 16,5 µM), og svak, om noen, affinitet for A 2B - og A 3 -adenosinreseptorene. Aktivering av A 2A -adenosinreseptoren av regadenoson gir koronar vasodilatasjon og øker koronar blodstrøm (CBF).» Engelsk originaltekst: "Regadenoson is a low affinity agonist (K i ≈ 1.3 µM) for the A 2A adenosine receptor, with at least 10-fold lower affinity for the A 1 adenosine receptor (K i > 16.5 µM), and weak, if any, affinity for the A 2B and A 3 adenosine receptors. Activation of the A 2A adenosine receptor by regadenoson produces coronary vasodilation and increases coronary blood flow (CBF)." ([DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16), versjon av 2018-12-21; hentet 2026-11-19). Regadenoson er kjent som en selektiv A2A-adenosinreseptoragonist, og dataene viser også binding til A1-, A2B- og A3-reseptorer. Effekten er godt dokumentert for koronar vasodilatasjon ved myokardperfusjonsavbildning.

Den teoretiske koblingen til anafylaksi er at A2A-signalering generelt har antiinflammatoriske effekter og kan dempe aktivering av mastceller og andre immunceller i prekliniske modeller. Samtidig kan adenosinreseptoraktivitet på mastceller (særlig A2B og A3) fremme degranulering, så effektretningen er usikker. Legemidlets vasodilaterende og blodtrykkssenkende virkning kan dessuten forverre hemodynamikken ved anafylaksi.

Prediksjonen hviler dermed kun på en høy TxGNN-score, uten støtte fra studier eller litteratur. De øvrige predikerte indikasjonene har enda svakere grunnlag:

| Predikert indikasjon | TxGNN-score | Vurdering |
|------|------|------|
| Næringsmiddelavhengig anstrengelsesutløst anafylaksi | 0,9974 | Samme resonnement som for anafylaksi; sjelden undertype uten data. Trolig drevet av likhet med overordnet term. |
| Esotropi | 0,9912 | Ingen plausibel mekanistisk sammenheng; scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. |
| Pseudoallergi | 0,9912 | Overlapper med anafylaksi; kun teoretisk mastcellemodulering med blandede adenosineffekter. |

---

## Klinisk studieevidens

Foreløpig er ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er ingen relatert litteratur tilgjengelig.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/001176 | Rapiscan | regadenoson | Myocardial Perfusion Imaging | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-regadenoson-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge, og 1 av 1 markedsføringstillatelse er gyldig.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-regadenoson-1 -->

---

<!-- review:begin no-lsmpc-20261225-regadenoson-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Rapiscan (EMA-produktnummer EMEA/H/C/001176), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Dette legemidlet er kun til bruk ved diagnostiske formål.
> Rapiscan er en selektiv koronar vasodilator for bruk hos voksne som et farmakologisk stressmiddel ved

Kilde: [Rapiscan — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/rapiscan-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/001176; preparatomtale oppdatert 17/12/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-regadenoson-1 -->

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (ikke fra preparatomtale):** Kunnskapsgrafen (PrimeKG) knytter legemidlet til blant annet hypertensjon, epilepsi, kronisk obstruktiv lungesykdom, astma, aortastenose, hypotensjon, atrioventrikulært blokk, sick sinus-syndrom, transitorisk iskemisk anfall, vertebrobasilær insuffisiens, perikarditt, mitralstenose, koronarsykdom, perikardeffusjon, karotisstenose og karotistrombose. Disse bør verifiseres mot preparatomtalen.
- **Legemiddelinteraksjoner (moderat alvorlighetsgrad):** Koffein, dipyridamol, dyfyllin, teofyllin, aminofyllin og oksytrifyllin. Metylxantiner er adenosinreseptorantagonister og kan dempe effekten av regadenoson, mens dipyridamol kan forsterke adenosinvirkninger.
- **Reseptorfarmakologi:** Regadenoson binder A1, A2A, A2B og A3. Ikke-selektiv aktivering kan forklare bivirkninger og gjør effekten på mastceller usikker.
- **Spesielt for anafylaksi:** Blodtrykksfall og vasodilatasjon kan være uheldig hos pasienter med anafylaktisk sirkulasjonssvikt.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er kun beregningsbasert (evidensnivå L5) uten kliniske studier eller litteratur. Mekanismen er tvetydig, siden A2A kan dempe, mens A2B/A3 kan fremme mastcelleaktivering, og de hemodynamiske virkningene kan være skadelige ved anafylaksi.

<!-- review:begin no-lic-20261201s-regadenoson-2 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er dessuten markedsført i Norge, med 1 gyldig markedsføringstillatelse av 1.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-regadenoson-2 -->

**For å gå videre kreves:**
- Preparatomtale med advarsler og kontraindikasjoner (kritisk mangel som blokkerer sikkerhetsscreening)
- Detaljerte data om virkningsmekanisme (f.eks. via DrugBank)
- Prekliniske data på regadenosons effekt på mastceller og i anafylaksemodeller
- Vurdering av administrasjonsvei og klinisk gjennomførbarhet, siden legemidlet gis intravenøst som diagnostisk middel
- Avklaring av regulatorisk status

<!-- review:begin no-lic-20261106-regadenoson-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status, siden den eneste tillatelsen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-regadenoson-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden den eneste tillatelsen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | «markedsført i Norge, N gyldige av N» → fjernet | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Rapiscan lagt inn som sitat | Avsnitt med kilder lagt til | [Rapiscan — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/rapiscan-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

