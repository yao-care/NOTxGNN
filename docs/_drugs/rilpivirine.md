---
layout: default
title: Rilpivirine
parent: Kun modellprediksjon (L5)
nav_order: 358
drugbank_id: DB08864
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "RILPIVIRINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Rilpivirine: predikert ny indikasjon Felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome) (evidensnivå L5). Opprinnelig indikasjon: HIV Infections"
---

# Rilpivirine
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

## Rilpivirine: Felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Oppsummering i én setning

Rilpivirin er en ikke-nukleosid revers transkriptasehemmer (NNRTI) som opprinnelig brukes til behandling av HIV-infeksjon.
TxGNN-modellen predikerer at legemidlet kan være effektivt mot **felint ervervet immunsviktsyndrom** (katte-immunsviktvirus), men dette støttes foreløpig kun av **0 kliniske studier** og **1 publikasjon** (en prekliniske biokjemisk og strukturell studie).
Indikasjonen er dessuten veterinær og har liten relevans for humant bruk.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | HIV Infections |
| Predikert ny indikasjon | Felint ervervet immunsviktsyndrom (feline acquired immunodeficiency syndrome) |
| TxGNN-prediksjonsscore | 0.9997 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 6 av 6) |
| Antall godkjenninger | 6 (gyldige: 6) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Rilpivirine (uoffisiell oversettelse): «Rilpivirin er et antiviralt legemiddel. […] Rilpivirin er en diarylpyrimidin ikke-nukleosid revers transkriptasehemmer (NNRTI) av humant immunsviktvirus type 1 (HIV-1) og hemmer HIV-1-replikasjon ved ikke-kompetitiv hemming av HIV-1 revers transkriptase (RT). Rilpivirin hemmer ikke de humane cellulære DNA-polymerasene α, β og γ.» Engelsk originaltekst: "Rilpivirine is an antiviral drug. […] Rilpivirine is a diarylpyrimidine non-nucleoside reverse transcriptase inhibitor (NNRTI) of human immunodeficiency virus type 1 (HIV-1) and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). Rilpivirine does not inhibit the human cellular DNA polymerases α, β and γ." ([DailyMed: Edurant (rilpivirine hydrochloride) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03880372-2c68-45c6-a53a-f420c49541d6), versjon av 2025-08-28; hentet 2026-11-19). Rilpivirin er likevel kjent som en NNRTI som hemmer HIV-1 revers transkriptase. Effekten ved HIV-infeksjon er etablert, og legemidlet inngår i flere kombinasjonsprodukter (blant annet med emtricitabin og tenofovir, og med dolutegravir eller kabotegravir).

Katte-immunsviktvirus (FIV) er et lentivirus som er i slekt med HIV. Det gir en plausibel mekanisme på klasseivå. En studie fra 2023 (PMID 38031646) sammenlignet NNRTI-er, inkludert rilpivirin, biokjemisk og strukturelt mot revers transkriptase fra FIV og HIV. Revers transkriptase hos FIV er imidlertid strukturelt forskjellig fra den hos HIV-1, og NNRTI-er har generelt begrenset aktivitet mot den. Det finnes ingen data fra dyr eller klinikk.

Den svært høye TxGNN-scoren skyldes trolig den delte lentivirus-/HIV-koblingen i sykdomsontologien. Den bør ikke tolkes som uavhengig støtte. Dette er en veterinær indikasjon og representerer ikke en reell mulighet for humant legemiddelrepurposing.

Andre rangerte prediksjoner gir heller ikke et sterkere grunnlag. Simian immunsviktvirusinfeksjon er i praksis den opprinnelige HIV-indikasjonen studert i en dyremodell (makak). «AIDS-relatert kompleks» og «medfødt HIV» overlapper med den opprinnelige indikasjonen. Den nevrologiske utviklingsforstyrrelsen på rang 3 har ingen synlig mekanistisk begrunnelse.

---

## Evidens fra kliniske studier

For toppindikasjonen (felint ervervet immunsviktsyndrom) er det for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | Preklinisk biokjemisk/strukturell studie | Journal of Veterinary Science | Sammenligner nevirapin, efavirenz og rilpivirin mot revers transkriptase fra FIV og HIV for å vurdere NNRTI-ers potensial mot FIV-infeksjon hos katt |

---

## Markedsinformasjon for Norge

<!-- review:begin no-lic-20261124-rilpivirine-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Ytterligere én kansellert godkjenning (Emtricitabine / Rilpivirine / Tenofovir Alafenamide Viatris, EMEA/H/C/006491) er ikke vist i tabellen.» Fjernet: ifølge EMAs data er godkjenningen EMEA/H/C/006491 (Emtricitabine / Rilpivirine / Tenofovir Alafenamide Viatris) gyldig («Authorised»), ikke kansellert, og den programgenererte lisenstabellen ovenfor viser alle godkjenningene i dataene. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261124-rilpivirine-1 -->

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/002264 | Edurant | rilpivirine hydrochloride | HIV Infections | Gyldig |
| EMEA/H/C/002312 | Eviplera | emtricitabine; rilpivirine hydrochloride; tenofovir disoproxil fumarate | HIV Infections | Gyldig |
| EMEA/H/C/004156 | Odefsey | emtricitabine; rilpivirine hydrochloride; tenofovir alafenamide | HIV Infections | Gyldig |
| EMEA/H/C/004427 | Juluca | dolutegravir sodium; rilpivirine hydrochloride | HIV Infections | Gyldig |
| EMEA/H/C/005060 | Rekambys | rilpivirine | HIV Infections | Gyldig |
| EMEA/H/C/006491 | Emtricitabine / Rilpivirine / Tenofovir Alafenamide Viatris | emtricitabine; rilpivirine hydrochloride; tenofovir alafenamide fumarate | HIV Infections | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-rilpivirine-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Edurant (EMA-produktnummer EMEA/H/C/002264), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> EDURANT, i kombinasjon med andre antiretrovirale legemidler, er indisert ved behandling av infeksjon med humant immunsviktvirus type 1 (hiv-1-infeksjon) hos voksne og pediatriske pasienter som veier minst 25 kg, uten kjente mutasjoner forbundet med resistens overfor klassen av ikke- nukleosid revers transkriptasehemmere (NNRTI-klassen), og med virusmengde ≤ 100 000 hiv-1-RNA kopier/ml (se pkt. 4.4 og 5.1).

Kilde: [Edurant — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/edurant-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/002264; preparatomtale oppdatert 11/04/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-rilpivirine-1 -->

## Sikkerhetsvurderinger

**Kontraindikasjoner fra kunnskapsgrafen** (kunnskapsgrafrelasjoner, ikke preparatomtale): langt QT-syndrom (inkludert familiært), torsades de pointes, leversvikt, leversykdom, fettlever og ikke-alkoholisk steatohepatitt, nyresykdom, Fanconi-syndrom, pyoureter, galleblæresykdom, kronisk hepatitt B-virusinfeksjon, fedme (inkludert monogen), hypofosfatemi, osteomalaci, rakitt, laktacidose og patologisk fraktur.

**Legemiddelinteraksjoner** (100 interaksjoner funnet; et utvalg vises):
- **Alvorlige (Major):** famotidin, ranitidin, cimetidin, omeprazol, esomeprazol, rabeprazol, deksansoprazol (syrehemmere som reduserer opptak), deksametason, dolasetron og cisaprid.
- **Moderate:** loperamid, aprepitant, klaritromycin, klotrimazol, bisakodyl, magnesiumoksid, aluminiumhydroksid, kalsiumkarbonat, ricinusolje og polyetylenglykol.

Ytterligere advarsler og kontraindikasjoner fra preparatomtalen er ikke tilgjengelige. Se preparatomtalen for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Evidensen er kun preklinisk (L4), og indikasjonen er veterinær med begrenset biologisk plausibilitet.

**For å gå videre kreves følgende:**
- Data om virkningsmekanisme (MOA), for eksempel fra DrugBank
- Preparatomtale med advarsler og kontraindikasjoner, som er nødvendig før sikkerhetsscreening
- In vitro- og in vivo-data som viser faktisk aktivitet mot FIV revers transkriptase
- En avklaring av om en veterinær indikasjon er relevant for prosjektets formål, eller om en human indikasjon bør prioriteres

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Edurant (rilpivirine hydrochloride) prescribing information, Janssen Products, LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03880372-2c68-45c6-a53a-f420c49541d6) |
| 2026-11-24 | Fjernet: «Ytterligere én kansellert godkjenning (…EMEA/H/C/006491) er ikke vist i tabellen» | Rettet | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Edurant lagt inn som sitat | Avsnitt med kilder lagt til | [Edurant — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/edurant-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

