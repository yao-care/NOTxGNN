---
layout: default
title: Remdesivir
parent: Kun modellprediksjon (L5)
nav_order: 354
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Remdesivir: predikert ny indikasjon Multippel endokrin neoplasi (evidensnivå L5). Opprinnelig indikasjon: COVID-19-virusinfeksjon"
monitor_inn: "REMDESIVIR"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
---

# Remdesivir
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **6** stk.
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

## Remdesivir: Fra COVID-19 til Multippel endokrin neoplasi
{: .text-alpha }

## Oppsummering i én setning

Remdesivir er et antiviralt middel (nukleotidanalog) som opprinnelig brukes til behandling av COVID-19.
TxGNN-modellen predikerer at det kan ha effekt mot **HIV-infeksjon** (den best dokumenterte av de predikerte indikasjonene), men beviset er svakt: det finnes bare **1 klinisk studie** (en farmakokinetikkstudie, ikke en effektstudie mot HIV) og litteratur som nesten utelukkende handler om COVID-19.
Den høyest rangerte prediksjonen, multippel endokrin neoplasi, har ingen støtte i studier eller litteratur.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | COVID-19-virusinfeksjon |
| Predikert ny indikasjon | HIV-infeksjon (rangert som nr. 2; nr. 1 er multippel endokrin neoplasi uten støtte i data) |
| TxGNN-prediksjonsscore | 0,9950 |
| Evidensnivå | L5 (HIV-infeksjon); L5 (multippel endokrin neoplasi) |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittene «Mechanism of Action» og «Microbiology» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Remdesivir (uoffisiell oversettelse): «Remdesivir er et antiviralt legemiddel med aktivitet mot alvorlig akutt respiratorisk syndrom-koronavirus 2 (SARS-CoV-2). […] Remdesivir er en hemmer av SARS-CoV-2 RNA-avhengig RNA-polymerase (RdRp), som er essensiell for virusreplikasjon. Remdesivir er et adenosinnukleotid-prodrug som distribueres inn i celler, der det metaboliseres til et nukleosidmonofosfat-intermediat av karboksylesterase 1 og/eller katepsin A, avhengig av celletypen.» Engelsk originaltekst: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), versjon av 2026-07-29; hentet 2026-11-19). Ut fra kjent informasjon er remdesivir en nukleotidanalog-prodrug som hemmer viral RNA-avhengig RNA-polymerase. Effekten mot COVID-19 er dokumentert i flere fase 3-studier.

HIV er også et RNA-virus, noe som gir en løs konseptuell begrunnelse. Likevel er HIV-replikasjon avhengig av revers transkriptase og integrasjon i vertens DNA, og remdesivir har ingen etablert anti-HIV-aktivitet. Den høye TxGNN-scoren er derfor først og fremst en grafbasert likhetsprediksjon, ikke en mekanistisk bekreftet kobling.

For de øvrige predikerte indikasjonene (multippel endokrin neoplasi, neuroutviklingsforstyrrelse, homozygot familiær hyperkolesterolemi) er det ikke identifisert noen plausibel mekanistisk kobling. Disse sykdommene skyldes arvelige genetiske defekter som ikke er relatert til remdesivirs antivirale mekanisme. Prediksjonene for felint og simiant immunsviktvirus (dyresykdommer) kommer fra TxGNN-modellen (deep learning) og gjenspeiler trolig likheter modellen har lært mellom beslektede sykdommer, som andre lentivirussykdommer, ikke biologisk evidens.

---

## Evidens fra kliniske studier

| Studienummer | Fase | Status | Antall deltakere | Hovedfunn |
|---------|------|------|------|---------|
| [NCT04385719](https://clinicaltrials.gov/study/NCT04385719) | Fase 2 | Fullført | 24 | Åpen, randomisert enkeltdose-IV-studie på friske frivillige i Uganda om hvordan faste kombinasjoner (tenofovir/lamivudin eller atazanavir/ritonavir) påvirker remdesivirs farmakokinetikk. Gir ingen effektdata for HIV. |

Merk: Kun studien for HIV-infeksjon er listet. Det finnes ingen registrerte studier for de øvrige predikerte indikasjonene.

---

## Litteraturevidens

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [33264556](https://pubmed.ncbi.nlm.nih.gov/33264556/) | 2021 | RCT | N Engl J Med | WHO Solidarity: reetablerte antivirale midler (inkl. remdesivir) ved COVID-19 på innlagte pasienter |
| [35817072](https://pubmed.ncbi.nlm.nih.gov/35817072/) | 2022 | RCT | Lancet Respir Med | Tiksagevimab-cilgavimab versus placebo hos innlagte COVID-19-pasienter som fikk remdesivir |
| [38675889](https://pubmed.ncbi.nlm.nih.gov/38675889/) | 2024 | RCT (post hoc) | Viruses | Ingen remdesivirresistens observert i fase 3 SIMPLE-studiene ved COVID-19 |
| [35229634](https://pubmed.ncbi.nlm.nih.gov/35229634/) | 2022 | In vitro/dyr | mBio | Kobicistat (HIV-booster) virker synergistisk med remdesivir mot SARS-CoV-2 in vitro og hos hamstere |
| [34696838](https://pubmed.ncbi.nlm.nih.gov/34696838/) | 2021 | Oversikt | The Enzymes | Mekanismer for hemming av viral RNA-replikasjon med nukleotidanaloger; sammenligner SARS-CoV-2 RdRp med HIV revers transkriptase |
| [34859557](https://pubmed.ncbi.nlm.nih.gov/34859557/) | 2022 | Kohort | HIV Medicine | Høy frekvens av potensielle legemiddelinteraksjoner hos HIV-positive som behandles for COVID-19 |
| [41136410](https://pubmed.ncbi.nlm.nih.gov/41136410/) | 2025 | Oversikt | Nat Rev Dis Primers | Oversikt over akutt SARS-CoV-2-infeksjon |
| [33002954](https://pubmed.ncbi.nlm.nih.gov/33002954/) | 2020 | Oversikt | Curr Opin HIV AIDS | Reetablerte legemidler mot COVID-19 |
| [36347057](https://pubmed.ncbi.nlm.nih.gov/36347057/) | 2022 | Oversikt | Top Antivir Med | CROI 2022: fremskritt i antiviral behandling for HIV, COVID-19 og viral hepatitt |
| [36097825](https://pubmed.ncbi.nlm.nih.gov/36097825/) | 2023 | Kohort | Clin Infect Dis | Subgenomisk RNA for å følge respons på remdesivir ved COVID-19 |

Litteraturen gir bare indirekte støtte for HIV; ingen publikasjoner viser anti-HIV-effekt av remdesivir.

---

## Informasjon om markedet i Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/005622 | Veklury | remdesivir | COVID-19 virus infection | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-remdesivir-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Veklury (EMA-produktnummer EMEA/H/C/005622), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Veklury er indisert til behandling av koronavirussykdom 2019 (covid-19) hos voksne og pediatriske pasienter (fra minst 4 ukers alder og som veier minst 3 kg):
> • med pneumoni som krever oksygenbehandling (oksygen ved lav eller høy strømning eller annen ikke-invasiv ventilasjon på begynnelsen av behandlingen)
> • som ikke krever oksygenbehandling, og som står i fare for å utvikle alvorlig covid-19 (se pkt. 5.1)

Kilde: [Veklury — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/veklury-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/005622; preparatomtale oppdatert 01/12/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-remdesivir-1 -->

## Cytotoksisitet

Ikke relevant: remdesivir er et antiviralt middel, ikke et antineoplastisk legemiddel.

---

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Interaksjonsoppslaget er fullført og viste 100 registrerte interaksjoner. Blant de oppførte er alle av moderat alvorlighetsgrad, blant annet med akarbose, doksycyklin, pioglitazon, amfotericin B, bupropion, mesalazin, klaritromycin, minocyklin, tetrasyklin, vankomycin, kanamycin, naltrekson, levofloksacin og neomycin.

For øvrig sikkerhetsinformasjon (advarsler og kontraindikasjoner), se preparatomtalen.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonene er kun støttet av modellscore. Den eneste studien er en farmakokinetikkstudie uten effektdata for HIV, og litteraturen dreier seg om COVID-19.

<!-- review:begin no-lic-20261124b-remdesivir-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Remdesivir har dessuten kun en kansellert godkjenning i Norge.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-remdesivir-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (kritisk datamangel som blokkerer sikkerhetsscreening)
- Data om virkningsmekanisme (MOA), f.eks. fra DrugBank
- Prekliniske data (in vitro-aktivitet mot HIV) før noen klinisk vurdering
- Avklaring av doseringsform og administrasjonsvei (remdesivir gis intravenøst)

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-11-24 | Fjernet: «Remdesivir har dessuten kun en kansellert godkjenning i Norge.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Veklury lagt inn som sitat | Avsnitt med kilder lagt til | [Veklury — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/veklury-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

